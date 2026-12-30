"""Deterministic PEP 8 naming helpers for models, fields, parameters, and methods."""

from __future__ import annotations

import keyword
import re

_PYDANTIC_RESERVED: frozenset[str] = frozenset(
    {
        "model_config",
        "model_fields",
        "model_computed_fields",
        "model_extra",
        "model_fields_set",
        "model_dump",
        "model_dump_json",
        "model_validate",
        "model_validate_json",
        "model_copy",
        "model_json_schema",
        "schema",
        "copy",
        "dict",
        "json",
    }
)

_UNCOUNTABLE_OR_NO_SINGULAR: frozenset[str] = frozenset(
    {
        "status",
        "class",
        "news",
        "series",
        "species",
        "data",
        "meta",
        "info",
        "settings",
        "details",
        "access",
        "address",
        "progress",
        "success",
        "process",
    }
)


def to_snake_case(value: str, *, fallback: str = "field") -> str:
    """Convert any string into a valid, PEP 8 snake_case Python identifier."""
    s = value.strip()
    if not s:
        return fallback

    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", s)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    s = re.sub(r"[^a-zA-Z0-9]+", "_", s)
    s = re.sub(r"_+", "_", s).strip("_").lower()

    if not s:
        s = fallback
    if s[0].isdigit():
        s = f"{fallback}_{s}"
    if keyword.iskeyword(s) or s in _PYDANTIC_RESERVED:
        s = f"{s}_"
    return s


def to_pascal_case(value: str, *, fallback: str = "Model") -> str:
    """Convert a string (path, key, domain) into a valid PascalCase class name."""
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", value)
    parts = [p for p in re.split(r"[^a-zA-Z0-9]+", s) if p]
    if not parts:
        return fallback
    result = "".join(p[:1].upper() + p[1:] for p in parts)
    if result[0].isdigit():
        result = f"{fallback}{result}"
    if keyword.iskeyword(result):
        result = f"{result}Model"
    return result


def singularize(word: str) -> str:
    """Simple deterministic English singularization for REST resource segments."""
    clean = re.sub(r"[^a-zA-Z0-9_]", "", word).lower()
    if not clean or len(clean) <= 2 or clean in _UNCOUNTABLE_OR_NO_SINGULAR:
        return clean or "item"
    if clean.endswith("ies") and len(clean) > 3:
        return clean[:-3] + "y"
    if clean.endswith(("sses", "xes", "ches", "shes", "zes")) and len(clean) > 4:
        return clean[:-2]
    if clean.endswith("s") and not clean.endswith("ss") and not clean.endswith("us"):
        return clean[:-1]
    return clean


def make_client_class_name(host: str) -> str:
    """Build a readable Client class name from a target host."""
    parts = [p for p in host.lower().split(".") if p and p not in {"www"}]
    if len(parts) > 1:
        parts = parts[:-1]
    base = to_pascal_case("_".join(parts), fallback="Api")
    if not base.endswith("Client"):
        base += "Client"
    return base


def make_endpoint_method_name(method: str, path_template: str) -> str:
    """Build a deterministic snake_case method name from HTTP method and path template."""
    verb = method.lower()
    raw_segments = [seg for seg in path_template.split("/") if seg]
    if not raw_segments:
        return f"{verb}_root"

    name_parts: list[str] = [verb]
    for seg in raw_segments:
        if seg.startswith("{") and seg.endswith("}"):
            param = to_snake_case(seg[1:-1], fallback="id")
            name_parts.append(f"by_{param}")
        else:
            cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", seg).strip("_").lower()
            if cleaned:
                name_parts.append(cleaned)

    raw_name = "_".join(name_parts)
    return to_snake_case(raw_name, fallback=f"{verb}_endpoint")


def make_env_var_name(param_name: str, prefix: str = "RETRACE") -> str:
    """Convert a secret parameter name into an uppercase environment variable name."""
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", param_name).strip("_").upper()
    return f"{prefix}_{cleaned}" if cleaned else f"{prefix}_SECRET"
