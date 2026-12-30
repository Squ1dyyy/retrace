"""Replay runner using curl_cffi (raw exchange replay and generated client replay)."""

from __future__ import annotations

import importlib.util
import inspect
import json
import os
import re
import sys
from collections import defaultdict
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from curl_cffi.requests import AsyncSession, Headers
from curl_cffi.requests.exceptions import HTTPError
from pydantic import BaseModel, ValidationError

from retrace.analyzer.clustering import cluster_exchanges
from retrace.analyzer.filters import filter_exchanges
from retrace.analyzer.secrets import extract_secret_values_from_exchange
from retrace.config import DEFAULT_IMPERSONATE, DEFAULT_TIMEOUT, EXCLUDED_CLIENT_HEADERS
from retrace.exceptions import ReplayError
from retrace.models import EndpointIR, ExchangeRecord, ReplayComparison
from retrace.replay.comparator import compare_responses


def build_exchange_url(exchange: ExchangeRecord, base_url_override: str | None = None) -> str:
    """Reconstruct the target URL (without query string) for an exchange."""
    if base_url_override:
        return f"{base_url_override.rstrip('/')}{exchange.path}"
    default_port = 443 if exchange.scheme == "https" else 80
    host_part = (
        exchange.host if exchange.port == default_port else f"{exchange.host}:{exchange.port}"
    )
    return f"{exchange.scheme}://{host_part}{exchange.path}"


def select_exchanges_for_verify(
    exchanges: Sequence[ExchangeRecord],
    allow_domains: Sequence[str],
    *,
    include_mutations: bool = False,
) -> list[ExchangeRecord]:
    """Select one fresh sample exchange per clustered endpoint (GET-only by default)."""
    filtered = filter_exchanges(exchanges, allow_domains)
    clusters = cluster_exchanges(filtered)
    selected: list[ExchangeRecord] = []
    for cluster in clusters:
        if not include_mutations and cluster.method.upper() != "GET":
            continue
        ok = [ex for ex in cluster.exchanges if 200 <= ex.status_code < 300]
        chosen = ok[-1] if ok else cluster.exchanges[-1]
        selected.append(chosen)
    return selected


async def replay_exchange_raw(
    exchange: ExchangeRecord,
    *,
    impersonate: str = DEFAULT_IMPERSONATE,
    proxy: str | None = None,
    timeout: float = DEFAULT_TIMEOUT,
    base_url_override: str | None = None,
) -> ReplayComparison:
    """Replay a recorded exchange directly via curl_cffi AsyncSession."""
    url = build_exchange_url(exchange, base_url_override=base_url_override)
    header_pairs = [
        (name, value)
        for name, value in exchange.request_headers
        if name.strip().lower() not in EXCLUDED_CLIENT_HEADERS
    ]
    headers = Headers(header_pairs)
    proxies = {"http": proxy, "https": proxy} if proxy else None

    body_data: bytes | None = exchange.request_body
    if body_data is None and exchange.request_body_text is not None:
        body_data = exchange.request_body_text.encode("utf-8")

    try:
        async with AsyncSession(
            impersonate=impersonate,
            timeout=timeout,
            proxies=proxies,
        ) as session:
            resp = await session.request(
                exchange.method,
                url,
                params=exchange.query_params or None,
                headers=headers,
                data=body_data,
            )
        return compare_responses(
            exchange,
            url=url,
            replay_status=resp.status_code,
            replay_body_text=resp.text,
        )
    except Exception as exc:
        return ReplayComparison(
            exchange_id=exchange.id,
            method=exchange.method,
            url=url,
            original_status=exchange.status_code,
            replay_status=None,
            status_match=False,
            error=str(exc),
        )


def _extract_path_param_values(endpoint: EndpointIR, actual_path: str) -> dict[str, Any]:
    """Extract path parameter values from an actual path matching endpoint.path_template."""
    normalized_template = endpoint.path_template.rstrip("/") or "/"
    normalized_actual = actual_path.rstrip("/") or "/"
    pattern_parts: list[str] = []
    for seg in normalized_template.split("/"):
        if seg.startswith("{") and seg.endswith("}"):
            param_name = seg[1:-1]
            pattern_parts.append(f"(?P<{param_name}>[^/]+)")
        else:
            pattern_parts.append(re.escape(seg))
    regex = re.compile("^" + "/".join(pattern_parts) + "$")
    match = regex.match(normalized_actual)
    if not match:
        raise ReplayError(
            f"Path '{actual_path}' does not match template '{endpoint.path_template}'."
        )

    param_types = {p.py_name: p.type_expr for p in endpoint.path_params}
    result: dict[str, Any] = {}
    for k, v in match.groupdict().items():
        result[k] = int(v) if param_types.get(k) == "int" and v.isdigit() else v
    return result


def _load_generated_client_class(client_path: Path) -> type[Any]:
    path = Path(client_path).resolve()
    if not path.is_file():
        raise ReplayError(f"Generated client file not found: {path}")

    import types

    pkg_name = f"_retrace_verify_pkg_{abs(hash(str(path.parent)))}"
    module_name = f"{pkg_name}.{path.stem}"

    pkg_mod = types.ModuleType(pkg_name)
    pkg_mod.__path__ = [str(path.parent)]
    sys.modules[pkg_name] = pkg_mod

    try:
        spec = importlib.util.spec_from_file_location(module_name, str(path))
        if spec is None or spec.loader is None:
            raise ReplayError(f"Unable to load Python module from {path}")
        mod = importlib.util.module_from_spec(spec)
        mod.__package__ = pkg_name
        sys.modules[module_name] = mod
        spec.loader.exec_module(mod)
    except Exception as exc:
        raise ReplayError(f"Failed importing generated client '{path}': {exc}") from exc

    for _, obj in inspect.getmembers(mod, inspect.isclass):
        if obj.__module__ == module_name and hasattr(obj, "_build_headers"):
            return obj

    raise ReplayError(f"No Retrace client class found inside '{path}'.")


def _serialize_model_result(result: Any) -> str | None:
    if result is None:
        return None
    if isinstance(result, BaseModel):
        return json.dumps(result.model_dump(by_alias=True, exclude_unset=True), ensure_ascii=False)
    if isinstance(result, list):
        serialized = [
            item.model_dump(by_alias=True, exclude_unset=True)
            if isinstance(item, BaseModel)
            else item
            for item in result
        ]
        return json.dumps(serialized, ensure_ascii=False)
    if isinstance(result, dict):
        return json.dumps(result, ensure_ascii=False)
    return str(result)


async def replay_with_generated_client(
    client_path: Path,
    endpoint: EndpointIR,
    exchange: ExchangeRecord,
    *,
    impersonate: str = DEFAULT_IMPERSONATE,
    proxy: str | None = None,
    timeout: float = DEFAULT_TIMEOUT,
    base_url_override: str | None = None,
) -> ReplayComparison:
    """Invoke a generated client method and validate HTTP status, JSON keys, and Pydantic schema."""
    url = build_exchange_url(exchange, base_url_override=base_url_override)
    client_cls = _load_generated_client_class(client_path)

    sig = inspect.signature(client_cls.__init__)
    extracted_secrets = extract_secret_values_from_exchange(exchange.request_headers)
    init_kwargs: dict[str, Any] = {
        "impersonate": impersonate,
        "timeout": timeout,
        "proxy": proxy,
    }
    if base_url_override:
        init_kwargs["base_url"] = base_url_override
    for param_name in sig.parameters:
        if param_name in extracted_secrets:
            env_name = f"RETRACE_{param_name.upper()}"
            if not os.environ.get(env_name):
                init_kwargs[param_name] = extracted_secrets[param_name]

    call_kwargs: dict[str, Any] = _extract_path_param_values(endpoint, exchange.path)

    q_by_name: dict[str, list[str]] = defaultdict(list)
    for k, v in exchange.query_params:
        q_by_name[k].append(v)
    for q in endpoint.query_params:
        vals = q_by_name.get(q.name)
        if not vals:
            continue
        if q.is_multi:
            if "list[int]" in q.type_expr:
                call_kwargs[q.py_name] = [int(v) if v.isdigit() else v for v in vals]
            else:
                call_kwargs[q.py_name] = vals
        else:
            raw_v = vals[0]
            call_kwargs[q.py_name] = (
                int(raw_v) if q.type_expr.startswith("int") and raw_v.isdigit() else raw_v
            )

    if (endpoint.request_body_model or endpoint.has_raw_json_body) and exchange.request_body_text:
        call_kwargs["payload"] = json.loads(exchange.request_body_text)

    try:
        async with client_cls(**init_kwargs) as client:
            method_fn = getattr(client, endpoint.method_name)
            result = await method_fn(**call_kwargs)
        replay_text = _serialize_model_result(result)
        return compare_responses(
            exchange,
            url=url,
            replay_status=exchange.status_code,
            replay_body_text=replay_text,
            pydantic_validated=True,
        )
    except ValidationError as exc:
        return ReplayComparison(
            exchange_id=exchange.id,
            method=exchange.method,
            url=url,
            original_status=exchange.status_code,
            replay_status=exchange.status_code,
            status_match=True,
            pydantic_validated=False,
            error=f"Pydantic validation failed: {exc}",
        )
    except HTTPError as exc:
        resp = getattr(exc, "response", None)
        status = getattr(resp, "status_code", None)
        body = getattr(resp, "text", None)
        if isinstance(status, int):
            return compare_responses(
                exchange,
                url=url,
                replay_status=status,
                replay_body_text=body,
                pydantic_validated=None,
            )
        return ReplayComparison(
            exchange_id=exchange.id,
            method=exchange.method,
            url=url,
            original_status=exchange.status_code,
            replay_status=None,
            status_match=False,
            error=str(exc),
        )
    except Exception as exc:
        return ReplayComparison(
            exchange_id=exchange.id,
            method=exchange.method,
            url=url,
            original_status=exchange.status_code,
            replay_status=None,
            status_match=False,
            error=str(exc),
        )
