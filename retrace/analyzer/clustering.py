"""URL normalization and endpoint clustering."""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Sequence
from dataclasses import dataclass, field

from retrace.analyzer.naming import singularize, to_snake_case
from retrace.models import ExchangeRecord, ParamSpec

_INT_RE = re.compile(r"^\d+$")
_UUID_RE = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
)
_HEX_RE = re.compile(r"^[0-9a-fA-F]{16,}$")
_LONG_TOKEN_RE = re.compile(r"^[a-zA-Z0-9_-]{20,}$")


@dataclass(slots=True)
class EndpointCluster:
    """Group of exchanges mapped to the same (method, host, path_template)."""

    method: str
    scheme: str
    host: str
    path_template: str
    path_params: list[ParamSpec] = field(default_factory=list)
    exchanges: list[ExchangeRecord] = field(default_factory=list)


def is_dynamic_segment(segment: str) -> bool:
    """Detect whether a single URL path segment looks like an ID, UUID, or hash token."""
    if not segment:
        return False
    if _INT_RE.match(segment):
        return True
    if _UUID_RE.match(segment):
        return True
    if _HEX_RE.match(segment):
        return True
    return bool(_LONG_TOKEN_RE.match(segment) and any(ch.isdigit() for ch in segment))


def _split_segments(path: str) -> list[str]:
    return [seg for seg in path.split("/") if seg]


def _choose_param_name(segments: list[str | None], pos: int, used_names: set[str]) -> str:
    """Pick a descriptive parameter name from the preceding static segment."""
    base = "id"
    if pos > 0 and segments[pos - 1] is not None:
        prev = segments[pos - 1]
        assert prev is not None
        if not re.match(r"^(api|v\d+)$", prev.lower()):
            sing = singularize(prev)
            candidate = to_snake_case(f"{sing}_id", fallback="id")
            base = candidate

    name = base
    counter = 2
    while name in used_names:
        name = f"{base}_{counter}"
        counter += 1
    used_names.add(name)
    return name


def cluster_exchanges(exchanges: Sequence[ExchangeRecord]) -> list[EndpointCluster]:
    """Cluster filtered exchanges into templated endpoints with inferred path parameters."""
    if not exchanges:
        return []

    by_shape: dict[
        tuple[str, str, int], list[tuple[ExchangeRecord, list[str], list[str | None]]]
    ] = defaultdict(list)
    for ex in exchanges:
        segs = _split_segments(ex.path)
        skel: list[str | None] = [None if is_dynamic_segment(s) else s for s in segs]
        by_shape[(ex.method.upper(), ex.host.lower(), len(segs))].append((ex, segs, skel))

    for (_method, _host, seg_len), items in by_shape.items():
        if seg_len == 0 or len(items) < 3:
            continue
        for pos in range(seg_len):
            buckets: dict[tuple[str | None, ...], list[int]] = defaultdict(list)
            for idx, (_ex, _segs, skel) in enumerate(items):
                if skel[pos] is None:
                    continue
                context_key = tuple(skel[:pos] + skel[pos + 1 :])
                buckets[context_key].append(idx)

            for indices in buckets.values():
                distinct_vals = {items[i][1][pos] for i in indices}
                if len(distinct_vals) >= 3:
                    for i in indices:
                        items[i][2][pos] = None

    grouped: dict[
        tuple[str, str, tuple[str | None, ...]], list[tuple[ExchangeRecord, list[str]]]
    ] = defaultdict(list)
    for (method, host, _seg_len), items in by_shape.items():
        for ex, segs, skel in items:
            grouped[(method, host, tuple(skel))].append((ex, segs))

    clusters: list[EndpointCluster] = []
    for (method, host, skel_tuple), members in grouped.items():
        skel_list = list(skel_tuple)
        used_names: set[str] = set()
        template_parts: list[str] = []
        path_params: list[ParamSpec] = []

        for pos, token in enumerate(skel_list):
            if token is not None:
                template_parts.append(token)
            else:
                param_name = _choose_param_name(skel_list, pos, used_names)
                observed = [segs[pos] for _ex, segs in members]
                param_type = "int" if all(_INT_RE.match(v) for v in observed) else "str"
                template_parts.append(f"{{{param_name}}}")
                path_params.append(
                    ParamSpec(
                        name=param_name,
                        py_name=param_name,
                        type_expr=param_type,
                        required=True,
                    )
                )

        path_template = "/" + "/".join(template_parts) if template_parts else "/"
        ex_list = sorted((ex for ex, _ in members), key=lambda e: (e.seq, e.id))
        scheme = ex_list[0].scheme
        clusters.append(
            EndpointCluster(
                method=method,
                scheme=scheme,
                host=host,
                path_template=path_template,
                path_params=path_params,
                exchanges=ex_list,
            )
        )

    clusters.sort(key=lambda c: (c.host, c.path_template, c.method))
    return clusters
