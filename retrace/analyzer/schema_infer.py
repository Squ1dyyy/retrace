"""Recursive JSON schema inference and merging into Pydantic v2 ModelSpecs."""

from __future__ import annotations

import re
from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Any, Literal

from retrace.codegen.naming import singularize, to_pascal_case, to_snake_case
from retrace.models import FieldSpec, ModelSpec

_DYNAMIC_KEY_RE = re.compile(
    r"^(?:\d+|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}|[0-9a-fA-F]{16,})$"
)


class InferredType:
    """Base class for internal inferred type AST nodes."""


@dataclass(frozen=True)
class UnknownType(InferredType):
    """Placeholder for element type of an empty list before merging."""


@dataclass(frozen=True)
class AnyType(InferredType):
    """Fallback Any type."""


@dataclass(frozen=True)
class NullType(InferredType):
    """JSON null value."""


@dataclass(frozen=True)
class PrimitiveType(InferredType):
    """JSON primitive: bool, int, float, or str."""

    kind: Literal["bool", "int", "float", "str"]


@dataclass
class ListType(InferredType):
    """JSON array with merged element type."""

    element: InferredType


@dataclass
class FieldAccumulator:
    """Accumulated type and presence statistics for one JSON object key."""

    inferred_type: InferredType
    present_count: int = 1
    has_null: bool = False


@dataclass
class ObjectType(InferredType):
    """JSON object with field presence tracking across merged samples."""

    fields: dict[str, FieldAccumulator] = field(default_factory=dict)
    sample_count: int = 1


@dataclass
class UnionType(InferredType):
    """Union of multiple incompatible inferred types."""

    options: list[InferredType] = field(default_factory=list)


def infer_value(value: Any) -> InferredType:
    """Infer an internal InferredType AST from a parsed Python JSON value."""
    if value is None:
        return NullType()
    if isinstance(value, bool):
        return PrimitiveType("bool")
    if isinstance(value, int):
        return PrimitiveType("int")
    if isinstance(value, float):
        return PrimitiveType("float")
    if isinstance(value, str):
        return PrimitiveType("str")
    if isinstance(value, list):
        if not value:
            return ListType(UnknownType())
        elem_type = infer_value(value[0])
        for item in value[1:]:
            elem_type = merge_types(elem_type, infer_value(item))
        return ListType(elem_type)
    if isinstance(value, dict):
        fields: dict[str, FieldAccumulator] = {}
        for k, v in value.items():
            key = str(k)
            if v is None:
                fields[key] = FieldAccumulator(
                    inferred_type=NullType(),
                    present_count=1,
                    has_null=True,
                )
            else:
                fields[key] = FieldAccumulator(
                    inferred_type=infer_value(v),
                    present_count=1,
                    has_null=False,
                )
        return ObjectType(fields=fields, sample_count=1)
    return AnyType()


def _flatten_union(t: InferredType) -> list[InferredType]:
    if isinstance(t, UnionType):
        out: list[InferredType] = []
        for opt in t.options:
            out.extend(_flatten_union(opt))
        return out
    return [t]


def _merge_objects(a: ObjectType, b: ObjectType) -> ObjectType:
    merged_fields: dict[str, FieldAccumulator] = {}
    all_keys = list(dict.fromkeys([*a.fields.keys(), *b.fields.keys()]))
    for key in all_keys:
        fa = a.fields.get(key)
        fb = b.fields.get(key)
        if fa is not None and fb is not None:
            merged_type = merge_types(fa.inferred_type, fb.inferred_type)
            merged_fields[key] = FieldAccumulator(
                inferred_type=merged_type,
                present_count=fa.present_count + fb.present_count,
                has_null=fa.has_null or fb.has_null,
            )
        elif fa is not None:
            merged_fields[key] = FieldAccumulator(
                inferred_type=fa.inferred_type,
                present_count=fa.present_count,
                has_null=fa.has_null,
            )
        else:
            assert fb is not None
            merged_fields[key] = FieldAccumulator(
                inferred_type=fb.inferred_type,
                present_count=fb.present_count,
                has_null=fb.has_null,
            )
    return ObjectType(fields=merged_fields, sample_count=a.sample_count + b.sample_count)


def merge_types(a: InferredType, b: InferredType) -> InferredType:
    """Recursively merge two InferredType trees according to spec rules."""
    if isinstance(a, UnknownType):
        return b
    if isinstance(b, UnknownType):
        return a
    if isinstance(a, AnyType) or isinstance(b, AnyType):
        return AnyType()
    if isinstance(a, NullType) and isinstance(b, NullType):
        return NullType()
    if isinstance(a, PrimitiveType) and isinstance(b, PrimitiveType):
        if a.kind == b.kind:
            return a
        if {a.kind, b.kind} == {"int", "float"}:
            return PrimitiveType("float")
        return UnionType([a, b])
    if isinstance(a, ListType) and isinstance(b, ListType):
        return ListType(merge_types(a.element, b.element))
    if isinstance(a, ObjectType) and isinstance(b, ObjectType):
        return _merge_objects(a, b)

    candidates = _flatten_union(a) + _flatten_union(b)
    merged: list[InferredType] = []

    for cand in candidates:
        if isinstance(cand, UnknownType):
            continue
        placed = False
        for idx, existing in enumerate(merged):
            if isinstance(existing, NullType) and isinstance(cand, NullType):
                placed = True
                break
            if isinstance(existing, PrimitiveType) and isinstance(cand, PrimitiveType):
                if existing.kind == cand.kind:
                    placed = True
                    break
                if {existing.kind, cand.kind} == {"int", "float"}:
                    merged[idx] = PrimitiveType("float")
                    placed = True
                    break
            if isinstance(existing, ListType) and isinstance(cand, ListType):
                merged[idx] = ListType(merge_types(existing.element, cand.element))
                placed = True
                break
            if isinstance(existing, ObjectType) and isinstance(cand, ObjectType):
                merged[idx] = _merge_objects(existing, cand)
                placed = True
                break
        if not placed:
            merged.append(cand)

    if not merged:
        return AnyType()
    if len(merged) == 1:
        return merged[0]
    return UnionType(merged)


def infer_from_samples(samples: Sequence[Any]) -> InferredType:
    """Infer and merge a unified type across multiple JSON samples."""
    if not samples:
        return AnyType()
    current = infer_value(samples[0])
    for sample in samples[1:]:
        current = merge_types(current, infer_value(sample))
    return current


@dataclass(slots=True)
class BuiltSchema:
    """Output of compiling an InferredType into Pydantic v2 ModelSpecs."""

    type_expr: str
    root_model_name: str | None
    is_list: bool
    models: list[ModelSpec]


class SchemaCompiler:
    """Compiles InferredType trees into topologically ordered Pydantic v2 ModelSpecs."""

    def __init__(self, used_model_names: set[str] | None = None) -> None:
        self._used_names: set[str] = used_model_names if used_model_names is not None else set()
        self._models: list[ModelSpec] = []

    def _allocate_name(self, preferred: str) -> str:
        base = to_pascal_case(preferred, fallback="Model")
        name = base
        counter = 2
        while name in self._used_names:
            name = f"{base}{counter}"
            counter += 1
        self._used_names.add(name)
        return name

    def compile(self, root_type: InferredType, root_name: str) -> BuiltSchema:
        self._models = []
        root_model_name: str | None = None
        is_list = False

        if isinstance(root_type, ObjectType):
            root_model_name = self._compile_object(root_type, root_name, source_path=root_name)
            type_expr = root_model_name
        elif isinstance(root_type, ListType):
            is_list = True
            item_hint = f"{root_name}Item"
            elem_expr = self._compile_type(root_type.element, item_hint, f"{root_name}[]")
            if isinstance(root_type.element, ObjectType):
                root_model_name = elem_expr
            type_expr = f"list[{elem_expr}]"
        else:
            type_expr = self._compile_type(root_type, root_name, root_name)

        return BuiltSchema(
            type_expr=type_expr,
            root_model_name=root_model_name,
            is_list=is_list,
            models=list(self._models),
        )

    def _compile_object(self, obj: ObjectType, name_hint: str, source_path: str) -> str:
        model_name = self._allocate_name(name_hint)
        fields: list[FieldSpec] = []
        used_field_names: set[str] = set()
        needs_populate_by_name = False

        for json_key, acc in obj.fields.items():
            py_name = to_snake_case(json_key, fallback="field")
            base_py = py_name
            suffix = 2
            while py_name in used_field_names:
                py_name = f"{base_py}_{suffix}"
                suffix += 1
            used_field_names.add(py_name)

            alias: str | None = json_key if py_name != json_key else None
            if alias is not None:
                needs_populate_by_name = True

            required = acc.present_count == obj.sample_count and not acc.has_null
            child_hint = f"{model_name}{to_pascal_case(json_key, fallback='Nested')}"
            field_path = f"{source_path}.{json_key}"

            type_expr = self._compile_type(acc.inferred_type, child_hint, field_path)
            if not required:
                type_expr = _ensure_optional(type_expr)
                default_expr: str | None = "None"
            else:
                default_expr = None

            fields.append(
                FieldSpec(
                    json_name=json_key,
                    py_name=py_name,
                    alias=alias,
                    type_expr=type_expr,
                    required=required,
                    default_expr=default_expr,
                )
            )

        self._models.append(
            ModelSpec(
                name=model_name,
                fields=fields,
                source_path=source_path,
                needs_populate_by_name=needs_populate_by_name,
            )
        )
        return model_name

    def _compile_type(self, t: InferredType, name_hint: str, source_path: str) -> str:
        if isinstance(t, (UnknownType, AnyType)):
            return "Any"
        if isinstance(t, NullType):
            return "Any | None"
        if isinstance(t, PrimitiveType):
            return t.kind
        if isinstance(t, ObjectType):
            if _is_dynamic_map(t):
                merged_val = _merge_map_values(t)
                val_hint = _singular_model_hint(name_hint)
                val_expr = self._compile_type(merged_val, val_hint, f"{source_path}{{*}}")
                return f"dict[str, {val_expr}]"
            return self._compile_object(t, name_hint, source_path)
        if isinstance(t, ListType):
            if isinstance(t.element, UnknownType):
                return "list[Any]"
            elem_hint = _singular_model_hint(name_hint)
            elem_expr = self._compile_type(t.element, elem_hint, f"{source_path}[]")
            return f"list[{elem_expr}]"
        if isinstance(t, UnionType):
            has_null = any(isinstance(opt, NullType) for opt in t.options)
            non_null = [opt for opt in t.options if not isinstance(opt, NullType)]
            if not non_null:
                return "Any | None"
            parts: list[str] = []
            for idx, opt in enumerate(non_null):
                sub_hint = name_hint if len(non_null) == 1 else f"{name_hint}Option{idx + 1}"
                expr = self._compile_type(opt, sub_hint, source_path)
                if expr not in parts:
                    parts.append(expr)
            joined = " | ".join(parts)
            return _ensure_optional(joined) if has_null else joined
        return "Any"


def _singular_model_hint(name_hint: str) -> str:
    """Turn e.g. GetItemsResponseItems into GetItemsResponseItem."""
    parts = [p for p in _split_pascal(name_hint) if p]
    if not parts:
        return "Item"
    last = parts[-1]
    sing = singularize(last)
    if sing != last.lower():
        parts[-1] = sing[:1].upper() + sing[1:]
        return "".join(parts)
    return f"{name_hint}Item"


def _is_dynamic_map(obj: ObjectType) -> bool:
    if len(obj.fields) < 2:
        return False

    if all(_DYNAMIC_KEY_RE.match(k) for k in obj.fields):
        return True

    if len(obj.fields) < 3:
        return False

    child_key_sets: list[set[str]] = []
    for acc in obj.fields.values():
        inner = _unwrap_optional_object(acc.inferred_type)
        if inner is None or len(inner.fields) < 2:
            return False
        child_key_sets.append(set(inner.fields.keys()))

    ref_keys = child_key_sets[0]
    similarities = [
        len(ref_keys & ks) / len(ref_keys | ks) for ks in child_key_sets[1:] if (ref_keys | ks)
    ]
    return bool(similarities) and (sum(similarities) / len(similarities)) >= 0.6


def _unwrap_optional_object(t: InferredType) -> ObjectType | None:
    if isinstance(t, ObjectType):
        return t
    if isinstance(t, UnionType):
        non_null = [opt for opt in t.options if not isinstance(opt, NullType)]
        if len(non_null) == 1 and isinstance(non_null[0], ObjectType):
            return non_null[0]
    return None


def _merge_map_values(obj: ObjectType) -> InferredType:
    iter_accs = iter(obj.fields.values())
    first = next(iter_accs)
    merged = (
        merge_types(first.inferred_type, NullType())
        if first.has_null and not isinstance(first.inferred_type, NullType)
        else first.inferred_type
    )
    for acc in iter_accs:
        val_type = (
            merge_types(acc.inferred_type, NullType())
            if acc.has_null and not isinstance(acc.inferred_type, NullType)
            else acc.inferred_type
        )
        merged = merge_types(merged, val_type)
    return merged


def _split_pascal(name: str) -> list[str]:
    return re.findall(r"[A-Z][a-z0-9]*|[a-z0-9]+", name)


def _ensure_optional(type_expr: str) -> str:
    parts = [p.strip() for p in type_expr.split("|")]
    if "None" in parts:
        return type_expr
    return f"{type_expr} | None"
