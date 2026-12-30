"""Core storage models for Retrace."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class SessionRecord(BaseModel):
    id: str
    name: str
    source: Literal["har", "mitmproxy"]
    source_meta: str | None = None
    created_at: str


class ExchangeCreate(BaseModel):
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
    id: int
