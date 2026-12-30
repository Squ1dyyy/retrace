"""Tests for replay comparator and live localhost replay (raw + generated client)."""

from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest

from retrace.analyzer.pipeline import analyze_session
from retrace.capture.har_importer import import_har_file
from retrace.codegen.generator import generate_client
from retrace.models import ExchangeRecord
from retrace.replay.comparator import compare_responses
from retrace.replay.runner import replay_exchange_raw, replay_with_generated_client
from retrace.storage.repository import StorageRepository

FIXTURE_HAR = Path(__file__).parent / "fixtures" / "sample_shop.har"


def _make_exchange(body: str, status: int = 200, path: str = "/api/v1/items/101") -> ExchangeRecord:
    return ExchangeRecord(
        id=1,
        session_id="s1",
        seq=1,
        timestamp="2026-12-30T00:00:00Z",
        method="GET",
        scheme="http",
        host="127.0.0.1",
        port=80,
        path=path,
        request_headers=[
            ("X-Custom-First", "v1"),
            ("Authorization", "Bearer expected-token"),
        ],
        status_code=status,
        response_content_type="application/json",
        response_body_text=body,
    )


def test_comparator_pass_403_and_key_diff() -> None:
    orig = _make_exchange('{"id": 101, "title": "Keyboard", "price": 100}')

    ok = compare_responses(
        orig,
        url="http://127.0.0.1/api/v1/items/101",
        replay_status=200,
        replay_body_text='{"id": 999, "title": "Other", "price": 50}',
    )
    assert ok.passed is True
    assert ok.status_match is True
    assert ok.keys_match is True
    assert ok.auth_blocked is False

    blocked = compare_responses(
        orig,
        url="http://127.0.0.1/api/v1/items/101",
        replay_status=403,
        replay_body_text='{"error": "forbidden"}',
    )
    assert blocked.passed is False
    assert blocked.auth_blocked is True

    drift = compare_responses(
        orig,
        url="http://127.0.0.1/api/v1/items/101",
        replay_status=200,
        replay_body_text='{"id": 101, "extraField": true}',
    )
    assert drift.passed is False
    assert drift.missing_keys == ["price", "title"]
    assert drift.extra_keys == ["extraField"]


class _LocalTestHandler(BaseHTTPRequestHandler):
    routes: dict[str, tuple[int, dict[str, Any]]] = {}
    received_headers: list[list[tuple[str, str]]] = []

    def do_GET(self) -> None:  # noqa: N802
        self.received_headers.append(list(self.headers.items()))
        auth = self.headers.get("Authorization")
        if auth != "Bearer super-secret-jwt-token":
            self._send_json(403, {"detail": "Forbidden"})
            return

        path_only = self.path.split("?", 1)[0]
        status, payload = self.routes.get(path_only, (404, {"detail": "not found"}))
        self._send_json(status, payload)

    def _send_json(self, status: int, payload: dict[str, Any]) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        return


@pytest.fixture()
def local_api_server():
    _LocalTestHandler.received_headers = []
    _LocalTestHandler.routes = {
        "/api/v1/items/101": (
            200,
            {
                "id": 101,
                "title": "Keyboard",
                "price": 100,
                "discount": 10,
                "isActive": True,
                "meta": {"createdAt": "2026-01-01"},
            },
        ),
        "/api/v1/items/202": (
            200,
            {
                "id": 202,
                "title": "Mouse",
            },
        ),
    }
    server = ThreadingHTTPServer(("127.0.0.1", 0), _LocalTestHandler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{port}"
    finally:
        server.shutdown()
        server.server_close()


async def test_replay_raw_and_generated_client_against_local_server(
    tmp_path: Path, local_api_server: str
) -> None:
    repo = StorageRepository(tmp_path / "sessions.db")
    imported = import_har_file(FIXTURE_HAR, repo, session_name="shop")
    exchanges = repo.get_exchanges_by_session(imported.session.id)

    ex_101 = next(ex for ex in exchanges if ex.method == "GET" and ex.path == "/api/v1/items/101")
    ex_202 = next(ex for ex in exchanges if ex.method == "GET" and ex.path == "/api/v1/items/202")

    res_ok = await replay_exchange_raw(ex_101, base_url_override=local_api_server)
    assert res_ok.passed is True
    assert res_ok.replay_status == 200
    assert res_ok.keys_match is True

    res_drift = await replay_exchange_raw(ex_202, base_url_override=local_api_server)
    assert res_drift.passed is False
    assert res_drift.status_match is True
    assert "price" in res_drift.missing_keys

    bad_auth_ex = ex_101.model_copy(
        update={"request_headers": [("Authorization", "Bearer wrong-token")]}
    )
    res_403 = await replay_exchange_raw(bad_auth_ex, base_url_override=local_api_server)
    assert res_403.passed is False
    assert res_403.replay_status == 403
    assert res_403.auth_blocked is True

    spec = analyze_session(
        exchanges,
        session_id=imported.session.id,
        allow_domains=["api.shop.example"],
    )
    out_dir = tmp_path / "generated"
    generate_client(spec, out_dir, single_file=False, run_ruff=True)

    item_ep = next(
        ep
        for ep in spec.endpoints
        if ep.method == "GET" and ep.path_template == "/api/v1/items/{item_id}"
    )
    res_client = await replay_with_generated_client(
        out_dir / "client.py",
        item_ep,
        ex_101,
        base_url_override=local_api_server,
    )
    assert res_client.passed is True
    assert res_client.pydantic_validated is True
