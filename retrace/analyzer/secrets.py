"""Secret detection and masking for HTTP request headers."""

from __future__ import annotations

import re
from collections.abc import Sequence

from retrace.analyzer.naming import make_env_var_name, to_snake_case
from retrace.config import EXCLUDED_CLIENT_HEADERS
from retrace.models import HeaderTemplateSpec, SecretParamSpec

EXACT_SECRET_HEADERS: frozenset[str] = frozenset(
    {
        "authorization",
        "proxy-authorization",
        "cookie",
        "x-api-key",
        "api-key",
        "apikey",
        "x-auth-token",
        "x-access-token",
        "x-csrf-token",
        "x-xsrf-token",
        "x-session-token",
        "x-session-id",
    }
)

SECRET_HEADER_SUBSTRINGS: tuple[str, ...] = (
    "token",
    "secret",
    "auth",
    "apikey",
    "api-key",
    "session",
    "key",
)

SAFE_HEADER_PREFIXES: tuple[str, ...] = (
    "sec-fetch-",
    "sec-ch-ua",
    "access-control-",
)

SAFE_HEADER_EXACT: frozenset[str] = frozenset(
    {
        "accept-encoding",
        "cache-control",
        "content-security-policy",
        "accept-language",
    }
)

KNOWN_VALUE_PREFIXES: tuple[str, ...] = ("Bearer ", "Basic ", "Token ", "JWT ")

_JWT_RE = re.compile(r"^eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+$")


def detect_value_prefix(value: str) -> str | None:
    """Detect auth scheme prefix like 'Bearer ' or 'Basic ' in a header value."""
    stripped = value.strip()
    for prefix in KNOWN_VALUE_PREFIXES:
        if stripped.startswith(prefix):
            return prefix
    return None


def is_secret_header(name: str, value: str) -> bool:
    """Return True if a header is likely carrying credentials, cookies, or tokens."""
    lower = name.strip().lower()
    if not lower:
        return False
    if lower in SAFE_HEADER_EXACT or any(lower.startswith(p) for p in SAFE_HEADER_PREFIXES):
        return False
    if lower in EXACT_SECRET_HEADERS:
        return True
    if any(sub in lower for sub in SECRET_HEADER_SUBSTRINGS):
        return True
    stripped = value.strip()
    if detect_value_prefix(stripped) is not None:
        return True
    return bool(_JWT_RE.match(stripped))


def _build_secret_spec(name: str, value: str) -> SecretParamSpec:
    lower = name.strip().lower()
    prefix = detect_value_prefix(value)

    if lower == "authorization":
        if prefix == "Bearer ":
            param_name = "auth_token"
        elif prefix == "Basic ":
            param_name = "auth_basic"
        else:
            param_name = "authorization"
        return SecretParamSpec(
            param_name=param_name,
            env_var=make_env_var_name(param_name),
            location="header",
            target_name=name,
            prefix=prefix,
            required=False,
        )

    if lower == "cookie":
        return SecretParamSpec(
            param_name="cookie",
            env_var=make_env_var_name("cookie"),
            location="cookie",
            target_name=name,
            prefix=None,
            required=False,
        )

    param_name = to_snake_case(name, fallback="secret_header")
    return SecretParamSpec(
        param_name=param_name,
        env_var=make_env_var_name(param_name),
        location="header",
        target_name=name,
        prefix=prefix,
        required=False,
    )


def mask_headers(
    raw_headers: Sequence[tuple[str, str]],
    registry: dict[str, SecretParamSpec],
) -> list[HeaderTemplateSpec]:
    """Convert raw ordered headers into HeaderTemplateSpecs, extracting secrets into registry.

    Preserves exact header order and casing while stripping hop-by-hop / auto-managed headers.
    """
    templated: list[HeaderTemplateSpec] = []
    seen_lower: set[str] = set()

    for name, value in raw_headers:
        lower = name.strip().lower()
        if not lower or lower in EXCLUDED_CLIENT_HEADERS:
            continue
        if lower in seen_lower and lower in EXACT_SECRET_HEADERS:
            continue
        seen_lower.add(lower)

        if is_secret_header(name, value):
            spec = _build_secret_spec(name, value)
            if spec.param_name not in registry:
                registry[spec.param_name] = spec
            else:
                spec = registry[spec.param_name]
            templated.append(
                HeaderTemplateSpec(
                    name=name,
                    value=None,
                    secret_param=spec.param_name,
                    secret_prefix=spec.prefix,
                )
            )
        else:
            templated.append(
                HeaderTemplateSpec(
                    name=name,
                    value=value,
                    secret_param=None,
                    secret_prefix=None,
                )
            )

    return templated


def extract_secret_values_from_exchange(
    raw_headers: Sequence[tuple[str, str]],
) -> dict[str, str]:
    """Extract raw secret parameter values from an exchange (used for local verify runs)."""
    values: dict[str, str] = {}
    for name, value in raw_headers:
        if is_secret_header(name, value):
            spec = _build_secret_spec(name, value)
            raw_val = value
            if spec.prefix and raw_val.startswith(spec.prefix):
                raw_val = raw_val[len(spec.prefix) :]
            values[spec.param_name] = raw_val
    return values
