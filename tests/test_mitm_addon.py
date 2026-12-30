"""Tests for mitmdump addon recording into SQLite."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from retrace.capture.mitm_addon import RetraceMitmAddon
from retrace.capture.proxy_runner import build_mitmdump_command
from retrace.storage.repository import StorageRepository


@dataclass
class _FakeHeaders:
    fields: list[tuple[bytes, bytes]] = field(default_factory=list)


@dataclass
class _FakeCookies:
    fields: list[tuple[str, str]] = field(default_factory=list)


@dataclass
class _FakeRequest:
    method: str
    scheme: str
    host: str
    pretty_host: str
    port: int
    path: str
    headers: _FakeHeaders
    cookies: _FakeCookies
    content: bytes = b""
    http_version: str = "HTTP/2.0"
    timestamp_start: float = 1700000000.0

    def get_content(self, strict: bool = False) -> bytes:  # noqa: ARG002
        return self.content

    def get_text(self, strict: bool = False) -> str:  # noqa: ARG002
        return self.content.decode("utf-8", errors="replace")


@dataclass
class _FakeResponse:
    status_code: int
    headers: _FakeHeaders
    content: bytes = b""
    http_version: str = "HTTP/2.0"
    timestamp_end: float = 1700000000.125

    def get_content(self, strict: bool = False) -> bytes:  # noqa: ARG002
        return self.content

    def get_text(self, strict: bool = False) -> str:  # noqa: ARG002
        return self.content.decode("utf-8", errors="replace")


@dataclass
class _FakeFlow:
    request: _FakeRequest
    response: _FakeResponse | None


def test_mitm_addon_preserves_wire_header_order_and_respects_allowlist(tmp_path: Path) -> None:
    db_path = tmp_path / "sessions.db"
    repo = StorageRepository(db_path)
    session = repo.create_session(name="live", source="mitmproxy")

    addon = RetraceMitmAddon(
        db_path=db_path,
        session_id=session.id,
        allow_domains=["api.shop.example"],
    )

    other_flow = _FakeFlow(
        request=_FakeRequest(
            method="GET",
            scheme="https",
            host="cdn.other.com",
            pretty_host="cdn.other.com",
            port=443,
            path="/bundle.js",
            headers=_FakeHeaders([(b"User-Agent", b"Chrome")]),
            cookies=_FakeCookies(),
        ),
        response=_FakeResponse(status_code=200, headers=_FakeHeaders(), content=b"var x=1;"),
    )
    addon.response(other_flow)

    api_flow = _FakeFlow(
        request=_FakeRequest(
            method="POST",
            scheme="https",
            host="api.shop.example",
            pretty_host="api.shop.example",
            port=443,
            path="/api/v1/items?lang=en&tag=a&tag=b",
            headers=_FakeHeaders(
                [
                    (b":method", b"POST"),
                    (b"X-Order-One", b"1"),
                    (b"Content-Type", b"application/json"),
                    (b"Authorization", b"Bearer live-tok"),
                    (b"x-lower-header", b"val"),
                ]
            ),
            cookies=_FakeCookies([("sid", "cookie-val")]),
            content=b'{"title": "Desk"}',
        ),
        response=_FakeResponse(
            status_code=201,
            headers=_FakeHeaders([(b"Content-Type", b"application/json; charset=utf-8")]),
            content=b'{"id": 500, "title": "Desk"}',
        ),
    )
    addon.response(api_flow)

    exchanges = repo.get_exchanges_by_session(session.id)
    assert len(exchanges) == 1
    ex = exchanges[0]
    assert ex.method == "POST"
    assert ex.path == "/api/v1/items"
    assert ex.query_params == [("lang", "en"), ("tag", "a"), ("tag", "b")]
    assert ex.request_headers == [
        ("X-Order-One", "1"),
        ("Content-Type", "application/json"),
        ("Authorization", "Bearer live-tok"),
        ("x-lower-header", "val"),
    ]
    assert ex.request_cookies == [("sid", "cookie-val")]
    assert json.loads(ex.response_body_text or "{}") == {"id": 500, "title": "Desk"}
    assert ex.duration_ms == 125


def test_build_mitmdump_command_includes_session_and_allowlist(tmp_path: Path) -> None:
    cmd = build_mitmdump_command(
        db_path=tmp_path / "sessions.db",
        session_id="sess-123",
        host="0.0.0.0",
        port=8080,
        allow_domains=["api.shop.example", "*.shop.example"],
    )
    assert "--listen-host" in cmd
    assert "0.0.0.0" in cmd
    assert "--listen-port" in cmd
    assert "8080" in cmd
    assert any("retrace_session=sess-123" in arg for arg in cmd)
    assert any("retrace_allow=api.shop.example,*.shop.example" in arg for arg in cmd)
