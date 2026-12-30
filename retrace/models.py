"""Shared Pydantic v2 domain and IR models for Retrace."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class SessionRecord(BaseModel):
    """Metadata for a traffic capture or HAR import session."""

    id: str
    name: str
    source: Literal["har", "mitmproxy"]
    source_meta: str | None = None
    created_at: str


class ExchangeCreate(BaseModel):
    """Input model for inserting a captured HTTP exchange into SQLite."""

    session_id: str
    seq: int
    timestamp: str
    method: str
    scheme: str
    host: str
    port: int
    path: str
    query_params: list[tuple[str, str]] = Field(default_factory=list)
    request_headers: list[tuple[str, str]] = Field(default_factory=list)
    request_cookies: list[tuple[str, str]] = Field(default_factory=list)
    request_content_type: str | None = None
    request_body: bytes | None = None
    request_body_text: str | None = None
    http_version: str | None = None
    status_code: int
    response_headers: list[tuple[str, str]] = Field(default_factory=list)
    response_content_type: str | None = None
    response_body: bytes | None = None
    response_body_text: str | None = None
    duration_ms: int | None = None


class ExchangeRecord(ExchangeCreate):
    """Persisted HTTP exchange row returned from SQLite."""

    id: int


class FieldSpec(BaseModel):
    """Single field inside a generated Pydantic v2 model."""

    json_name: str
    py_name: str
    alias: str | None = None
    type_expr: str
    required: bool = True
    default_expr: str | None = None


class ModelSpec(BaseModel):
    """Generated Pydantic v2 model definition."""

    name: str
    fields: list[FieldSpec] = Field(default_factory=list)
    source_path: str = ""
    needs_populate_by_name: bool = False


class SecretParamSpec(BaseModel):
    """Secret extracted from headers/cookies into Client __init__ / os.environ."""

    param_name: str
    env_var: str
    location: Literal["header", "cookie", "query"] = "header"
    target_name: str
    prefix: str | None = None
    required: bool = False


class HeaderTemplateSpec(BaseModel):
    """Ordered header entry that may reference a secret parameter."""

    name: str
    value: str | None = None
    secret_param: str | None = None
    secret_prefix: str | None = None


class ParamSpec(BaseModel):
    """Path or query parameter specification for a client method."""

    name: str
    py_name: str
    type_expr: str = "str"
    required: bool = True
    default_expr: str | None = None
    is_multi: bool = False


class EndpointIR(BaseModel):
    """Intermediate representation of a clustered HTTP endpoint."""

    method: str
    host: str
    scheme: str
    path_template: str
    method_name: str
    path_params: list[ParamSpec] = Field(default_factory=list)
    query_params: list[ParamSpec] = Field(default_factory=list)
    headers: list[HeaderTemplateSpec] = Field(default_factory=list)
    request_body_model: str | None = None
    request_body_is_list: bool = False
    request_content_type: str | None = None
    has_raw_json_body: bool = False
    response_model: str | None = None
    response_type_expr: str = "dict[str, Any] | list[Any] | str | None"
    response_is_list: bool = False
    response_is_json: bool = False
    expected_status_codes: list[int] = Field(default_factory=list)
    sample_exchange_ids: list[int] = Field(default_factory=list)
    sample_count: int = 0


class ClientSpecIR(BaseModel):
    """Complete intermediate representation used to render models.py and client.py."""

    session_id: str
    client_class_name: str
    base_url: str
    impersonate: str
    secrets: list[SecretParamSpec] = Field(default_factory=list)
    default_headers: list[HeaderTemplateSpec] = Field(default_factory=list)
    models: list[ModelSpec] = Field(default_factory=list)
    endpoints: list[EndpointIR] = Field(default_factory=list)


class ReplayComparison(BaseModel):
    """Result of comparing a replayed HTTP response against an original exchange."""

    exchange_id: int
    method: str
    url: str
    original_status: int
    replay_status: int | None = None
    status_match: bool = False
    auth_blocked: bool = False
    json_checked: bool = False
    missing_keys: list[str] = Field(default_factory=list)
    extra_keys: list[str] = Field(default_factory=list)
    keys_match: bool = True
    pydantic_validated: bool | None = None
    error: str | None = None

    @property
    def passed(self) -> bool:
        if self.error is not None:
            return False
        if not self.status_match:
            return False
        if self.json_checked and not self.keys_match:
            return False
        return self.pydantic_validated is not False
