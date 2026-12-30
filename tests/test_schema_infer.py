"""Tests for recursive JSON schema inference and merging."""

from __future__ import annotations

from retrace.analyzer.schema_infer import SchemaCompiler, infer_from_samples


def test_merge_required_optional_nested_and_numeric_widening() -> None:
    samples = [
        {
            "id": 101,
            "title": "Keyboard",
            "price": 100,
            "discount": 10,
            "isActive": True,
            "class": "hardware",
            "meta": {"createdAt": "2026-01-01"},
        },
        {
            "id": 202,
            "title": "Mouse",
            "price": 49.99,
            "isActive": False,
            "class": "hardware",
            "meta": {"createdAt": "2026-01-02", "updatedBy": "admin"},
        },
    ]

    inferred = infer_from_samples(samples)
    built = SchemaCompiler().compile(inferred, "GetItemResponse")

    assert built.root_model_name == "GetItemResponse"
    assert not built.is_list
    assert [m.name for m in built.models] == ["GetItemResponseMeta", "GetItemResponse"]

    meta_model = built.models[0]
    meta_fields = {f.json_name: f for f in meta_model.fields}
    assert meta_fields["createdAt"].required is True
    assert meta_fields["createdAt"].py_name == "created_at"
    assert meta_fields["createdAt"].alias == "createdAt"
    assert meta_fields["updatedBy"].required is False
    assert meta_fields["updatedBy"].type_expr == "str | None"
    assert meta_fields["updatedBy"].default_expr == "None"

    root_model = built.models[1]
    root_fields = {f.json_name: f for f in root_model.fields}
    assert root_fields["id"].type_expr == "int"
    assert root_fields["price"].type_expr == "float"
    assert root_fields["discount"].required is False
    assert root_fields["discount"].type_expr == "int | None"
    assert root_fields["isActive"].type_expr == "bool"
    assert root_fields["class"].py_name == "class_"
    assert root_fields["class"].alias == "class"
    assert root_fields["meta"].type_expr == "GetItemResponseMeta"


def test_bool_and_int_do_not_collapse_to_int() -> None:
    samples = [{"flag": True}, {"flag": 1}]
    inferred = infer_from_samples(samples)
    built = SchemaCompiler().compile(inferred, "FlagResponse")

    field = built.models[0].fields[0]
    assert field.type_expr == "bool | int"


def test_root_array_empty_lists_and_empty_objects() -> None:
    arr_inferred = infer_from_samples([[{"id": 1}, {"id": 2, "note": None}]])
    arr_built = SchemaCompiler().compile(arr_inferred, "ListUsersResponse")
    assert arr_built.is_list is True
    assert arr_built.type_expr == "list[ListUsersResponseItem]"
    assert arr_built.root_model_name == "ListUsersResponseItem"
    note_field = next(f for f in arr_built.models[0].fields if f.json_name == "note")
    assert note_field.required is False
    assert note_field.type_expr == "Any | None"

    edge_samples = [
        {"tags": [], "alwaysEmpty": [], "extra": {}},
        {"tags": ["a", "b"], "alwaysEmpty": [], "extra": {}},
    ]
    edge_built = SchemaCompiler().compile(infer_from_samples(edge_samples), "EdgeResponse")
    root = edge_built.models[-1]
    fields = {f.json_name: f for f in root.fields}
    assert fields["tags"].type_expr == "list[str]"
    assert fields["alwaysEmpty"].type_expr == "list[Any]"
    assert fields["extra"].type_expr == "EdgeResponseExtra"
    assert edge_built.models[0].fields == []


def test_dynamic_map_detection_collapses_id_and_slug_maps_but_keeps_structs() -> None:
    sample = {
        "articleRefs": {
            "101": {"id": 101, "title": "First", "score": 10},
            "202": {"id": 202, "title": "Second"},
        },
        "hubRefs": {
            "python": {"id": "1", "alias": "python", "title": "Python"},
            "rust": {"id": "2", "alias": "rust", "title": "Rust"},
            "go": {"id": "3", "alias": "go", "title": "Go", "isProfiled": True},
        },
        "details": {
            "author": {"id": 1, "alias": "alice"},
            "statistics": {"views": 100, "score": 5},
            "meta": {"published": "2026-01-01", "lang": "ru"},
        },
    }

    built = SchemaCompiler().compile(infer_from_samples([sample]), "FeedResponse")
    root = built.models[-1]
    fields = {f.json_name: f for f in root.fields}

    assert fields["articleRefs"].type_expr == "dict[str, FeedResponseArticleRef]"
    assert fields["hubRefs"].type_expr == "dict[str, FeedResponseHubRef]"
    assert fields["details"].type_expr == "FeedResponseDetails"

    article_model = next(m for m in built.models if m.name == "FeedResponseArticleRef")
    article_fields = {f.json_name: f for f in article_model.fields}
    assert article_fields["id"].required is True
    assert article_fields["score"].required is False
    assert article_fields["score"].type_expr == "int | None"

    hub_model = next(m for m in built.models if m.name == "FeedResponseHubRef")
    hub_fields = {f.json_name: f for f in hub_model.fields}
    assert hub_fields["isProfiled"].required is False
    assert hub_fields["isProfiled"].type_expr == "bool | None"
