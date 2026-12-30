"""End-to-end traffic analysis pipeline: Exchanges -> ClientSpecIR."""

from __future__ import annotations

import json
from collections import defaultdict
from collections.abc import Sequence
from typing import Any

from retrace.analyzer.clustering import EndpointCluster, cluster_exchanges
from retrace.analyzer.filters import filter_exchanges
from retrace.analyzer.schema_infer import SchemaCompiler, infer_from_samples
from retrace.analyzer.secrets import mask_headers
from retrace.analyzer.naming import (
    make_client_class_name,
    make_endpoint_method_name,
    to_pascal_case,
    to_snake_case,
)
from retrace.config import DEFAULT_IMPERSONATE
from retrace.exceptions import AnalysisError
from retrace.models import (
    ClientSpecIR,
    EndpointIR,
    ExchangeRecord,
    HeaderTemplateSpec,
    ModelSpec,
    ParamSpec,
    SecretParamSpec,
)


def _try_parse_json(text: str | None) -> tuple[bool, Any]:
    if not text or not text.strip():
        return False, None
    try:
        return True, json.loads(text)
    except json.JSONDecodeError:
        return False, None


def _merge_query_params(
    exchanges: Sequence[ExchangeRecord],
    reserved_py_names: set[str],
) -> list[ParamSpec]:
    """Merge query parameters across all samples of an endpoint cluster."""
    presence: dict[str, int] = defaultdict(int)
    multi: set[str] = set()
    values_by_key: dict[str, list[str]] = defaultdict(list)

    for ex in exchanges:
        per_req_counts: dict[str, int] = defaultdict(int)
        for k, v in ex.query_params:
            per_req_counts[k] += 1
            values_by_key[k].append(v)
        for k, cnt in per_req_counts.items():
            presence[k] += 1
            if cnt > 1:
                multi.add(k)

    specs: list[ParamSpec] = []
    used = set(reserved_py_names)
    total = len(exchanges)

    for key in sorted(presence.keys()):
        py_name = to_snake_case(key, fallback="param")
        base = py_name
        idx = 2
        while py_name in used:
            py_name = f"{base}_{idx}"
            idx += 1
        used.add(py_name)

        is_multi = key in multi
        vals = values_by_key[key]
        is_int = bool(vals) and all(v.isdigit() for v in vals)
        elem_type = "int" if is_int else "str"
        base_type = f"list[{elem_type}]" if is_multi else elem_type
        required = presence[key] == total
        type_expr = base_type if required else f"{base_type} | None"

        specs.append(
            ParamSpec(
                name=key,
                py_name=py_name,
                type_expr=type_expr,
                required=required,
                default_expr=None if required else "None",
                is_multi=is_multi,
            )
        )

    specs.sort(key=lambda p: (not p.required, p.name))
    return specs


def _select_representative_headers(
    cluster: EndpointCluster,
    secret_registry: dict[str, SecretParamSpec],
) -> list[HeaderTemplateSpec]:
    """Use the most recent 2xx exchange (or latest exchange) as header template."""
    preferred = [ex for ex in cluster.exchanges if 200 <= ex.status_code < 300]
    chosen = preferred[-1] if preferred else cluster.exchanges[-1]
    return mask_headers(chosen.request_headers, secret_registry)


def _compute_common_headers(
    endpoints: Sequence[EndpointIR],
) -> list[HeaderTemplateSpec]:
    """Extract session-wide default headers common to all endpoints (preserving order)."""
    if not endpoints:
        return []
    first = endpoints[0].headers
    if len(endpoints) == 1:
        return list(first)

    common: list[HeaderTemplateSpec] = []
    for h in first:
        sig = (h.name, h.value, h.secret_param, h.secret_prefix)
        if all(
            any((eh.name, eh.value, eh.secret_param, eh.secret_prefix) == sig for eh in ep.headers)
            for ep in endpoints[1:]
        ):
            common.append(h)
    return common


def analyze_session(
    exchanges: Sequence[ExchangeRecord],
    session_id: str,
    allow_domains: Sequence[str],
    *,
    impersonate: str = DEFAULT_IMPERSONATE,
    class_name: str | None = None,
    include_html: bool = False,
) -> ClientSpecIR:
    """Filter, cluster, mask secrets, infer JSON schemas, and build a ClientSpecIR."""
    filtered = filter_exchanges(exchanges, allow_domains, include_html=include_html)
    if not filtered:
        raise AnalysisError(
            "No matching API exchanges found after applying domain allowlist and noise filters."
        )

    clusters = cluster_exchanges(filtered)
    if not clusters:
        raise AnalysisError("No endpoints could be clustered from the filtered exchanges.")

    primary_host = clusters[0].host
    primary_scheme = clusters[0].scheme
    base_url = f"{primary_scheme}://{primary_host}"
    client_class_name = class_name or make_client_class_name(primary_host)

    secret_registry: dict[str, SecretParamSpec] = {}
    used_model_names: set[str] = {client_class_name}
    compiler = SchemaCompiler(used_model_names=used_model_names)
    all_models: list[ModelSpec] = []
    endpoints: list[EndpointIR] = []
    used_method_names: set[str] = set()

    for cluster in clusters:
        base_method_name = make_endpoint_method_name(cluster.method, cluster.path_template)
        method_name = base_method_name
        suffix = 2
        while method_name in used_method_names:
            method_name = f"{base_method_name}_{suffix}"
            suffix += 1
        used_method_names.add(method_name)

        endpoint_pascal = to_pascal_case(method_name, fallback="Endpoint")
        headers = _select_representative_headers(cluster, secret_registry)

        reserved_param_names = {p.py_name for p in cluster.path_params} | {"payload", "headers"}
        query_params = _merge_query_params(cluster.exchanges, reserved_param_names)

        req_samples: list[Any] = []
        req_ct: str | None = None
        for ex in cluster.exchanges:
            if ex.request_content_type:
                req_ct = ex.request_content_type
            ok, parsed = _try_parse_json(ex.request_body_text)
            if ok:
                req_samples.append(parsed)

        request_body_model: str | None = None
        request_body_is_list = False
        has_raw_json_body = False
        if req_samples:
            req_inferred = infer_from_samples(req_samples)
            built_req = compiler.compile(req_inferred, f"{endpoint_pascal}Request")
            if built_req.root_model_name:
                all_models.extend(built_req.models)
                request_body_model = built_req.root_model_name
                request_body_is_list = built_req.is_list
            else:
                has_raw_json_body = True

        ok_exchanges = [ex for ex in cluster.exchanges if 200 <= ex.status_code < 300]
        resp_samples: list[Any] = []
        for ex in ok_exchanges:
            ok, parsed = _try_parse_json(ex.response_body_text)
            if ok:
                resp_samples.append(parsed)

        response_model: str | None = None
        response_is_list = False
        response_is_json = False
        if resp_samples:
            response_is_json = True
            resp_inferred = infer_from_samples(resp_samples)
            built_resp = compiler.compile(resp_inferred, f"{endpoint_pascal}Response")
            all_models.extend(built_resp.models)
            response_model = built_resp.root_model_name
            response_is_list = built_resp.is_list
            response_type_expr = built_resp.type_expr
        elif ok_exchanges and all(
            ex.status_code == 204 or not ex.response_body_text for ex in ok_exchanges
        ):
            response_type_expr = "None"
        else:
            response_type_expr = "str"

        expected_statuses = sorted({ex.status_code for ex in (ok_exchanges or cluster.exchanges)})
        sample_ids = [ex.id for ex in cluster.exchanges]

        endpoints.append(
            EndpointIR(
                method=cluster.method,
                host=cluster.host,
                scheme=cluster.scheme,
                path_template=cluster.path_template,
                method_name=method_name,
                path_params=cluster.path_params,
                query_params=query_params,
                headers=headers,
                request_body_model=request_body_model,
                request_body_is_list=request_body_is_list,
                request_content_type=req_ct,
                has_raw_json_body=has_raw_json_body,
                response_model=response_model,
                response_type_expr=response_type_expr,
                response_is_list=response_is_list,
                response_is_json=response_is_json,
                expected_status_codes=expected_statuses,
                sample_exchange_ids=sample_ids,
                sample_count=len(cluster.exchanges),
            )
        )

    default_headers = _compute_common_headers(endpoints)
    secrets = list(secret_registry.values())

    return ClientSpecIR(
        session_id=session_id,
        client_class_name=client_class_name,
        base_url=base_url,
        impersonate=impersonate,
        secrets=secrets,
        default_headers=default_headers,
        models=all_models,
        endpoints=endpoints,
    )
