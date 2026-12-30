"""Noise filtering and domain allowlist matching for captured exchanges."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import PurePosixPath

from retrace.config import STATIC_EXTENSIONS, STATIC_MIME_EXACT, STATIC_MIME_PREFIXES
from retrace.models import ExchangeRecord


def matches_allowlist(host: str, allow_domains: Sequence[str]) -> bool:
    """Return True if host matches any exact domain or wildcard (*.example.com) in allowlist."""
    host_l = host.strip().lower()
    if not host_l or not allow_domains:
        return False

    for pattern in allow_domains:
        pat = pattern.strip().lower()
        if not pat:
            continue
        if pat.startswith("*."):
            suffix = pat[2:]
            if host_l.endswith("." + suffix) and len(host_l) > len(suffix) + 1:
                return True
        elif host_l == pat:
            return True
    return False


def is_static_path(path: str) -> bool:
    """Return True if the URL path ends with a known static asset extension."""
    suffix = PurePosixPath(path.lower()).suffix
    return suffix in STATIC_EXTENSIONS


def is_static_mime(content_type: str | None, *, include_html: bool = False) -> bool:
    """Return True if the MIME type corresponds to static assets (or HTML by default)."""
    if not content_type:
        return False
    mime = content_type.split(";", 1)[0].strip().lower()
    if not mime:
        return False
    if any(mime.startswith(prefix) for prefix in STATIC_MIME_PREFIXES):
        return True
    if mime in STATIC_MIME_EXACT:
        return True
    return not include_html and mime == "text/html"


def filter_exchanges(
    exchanges: Sequence[ExchangeRecord],
    allow_domains: Sequence[str],
    *,
    include_html: bool = False,
) -> list[ExchangeRecord]:
    """Filter captured exchanges by allowlist, dropping OPTIONS preflights and static noise."""
    result: list[ExchangeRecord] = []
    for ex in exchanges:
        if not matches_allowlist(ex.host, allow_domains):
            continue
        if ex.method.upper() == "OPTIONS":
            continue
        if is_static_path(ex.path):
            continue
        if is_static_mime(ex.response_content_type, include_html=include_html):
            continue
        result.append(ex)
    return result
