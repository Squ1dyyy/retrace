"""End-to-end CLI and edge-case tests."""

from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from typer.testing import CliRunner

from retrace.analyzer.pipeline import analyze_session
from retrace.cli import app
from retrace.codegen.generator import generate_client
from retrace.models import ExchangeRecord

FIXTURE_HAR = Path(__file__).parent / "fixtures" / "sample_shop.har"
runner = CliRunner()


class _E2EHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802
        path_only = self.path.split("?", 1)[0]
        if path_only == "/api/v1/items":
            self._send_json(
                200,
                {
                    "total": 1,
                    "nextCursor": None,
                    "items": [
                        {
                            "id": 101,
                            "title": "Keyboard",
                            "class": "hardware",
                            "price": 100,
                            "inStock": True,
                        }
                    ],
                },
            )
        elif path_only in ("/api/v1/items/101", "/api/v1/items/202"):
            self._send_json(
                200,
                {
                    "id": 202,
                    "title": "Mouse",
                    "price": 49.99,
                    "isActive": False,
                    "meta": {"createdAt": "2026-01-02", "updatedBy": "admin"},
                },
            )
        elif path_only == "/api/v1/profile":
            self._send_json(200, {"userId": 7, "name": "Alice"})
        else:
            self._send_json(404, {"error": "not found"})

    def _send_json(self, status: int, payload: dict[str, Any]) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        return


def test_full_cli_pipeline_import_inspect_generate_verify(tmp_path: Path) -> None:
    db_path = tmp_path / "sessions.db"
    out_dir = tmp_path / "generated"

    res_imp = runner.invoke(
        app,
        ["import-har", str(FIXTURE_HAR), "--name", "shop-e2e", "--db", str(db_path)],
    )
    assert res_imp.exit_code == 0, res_imp.output
    assert "api.shop.example" in res_imp.output

    res_sess = runner.invoke(app, ["sessions", "--db", str(db_path)])
    assert res_sess.exit_code == 0, res_sess.output
    assert "shop-e2e" in res_sess.output

    res_insp = runner.invoke(
        app,
        ["inspect", "latest", "--allow", "api.shop.example", "--db", str(db_path)],
        env={"COLUMNS": "160"},
    )
    assert res_insp.exit_code == 0, res_insp.output
    assert "/api/v1/items/{item_id}" in res_insp.output
    assert "RETRACE_AUTH_TOKEN" in res_insp.output

    res_gen = runner.invoke(
        app,
        [
            "generate",
            "latest",
            "--allow",
            "api.shop.example",
            "--out",
            str(out_dir),
            "--impersonate",
            "chrome124",
            "--db",
            str(db_path),
        ],
    )
    assert res_gen.exit_code == 0, res_gen.output
    assert (out_dir / "models.py").is_file()
    assert (out_dir / "client.py").is_file()

    server = ThreadingHTTPServer(("127.0.0.1", 0), _E2EHandler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        base_url = f"http://127.0.0.1:{port}"
        res_ver_raw = runner.invoke(
            app,
            [
                "verify",
                "latest",
                "--allow",
                "api.shop.example",
                "--base-url",
                base_url,
                "--db",
                str(db_path),
            ],
        )
        assert res_ver_raw.exit_code == 0, res_ver_raw.output
        assert "PASS" in res_ver_raw.output

        res_ver_client = runner.invoke(
            app,
            [
                "verify",
                "latest",
                "--allow",
                "api.shop.example",
                "--client",
                str(out_dir / "client.py"),
                "--base-url",
                base_url,
                "--db",
                str(db_path),
            ],
        )
        assert res_ver_client.exit_code == 0, res_ver_client.output
        assert "PASS" in res_ver_client.output
    finally:
        server.shutdown()
        server.server_close()


def test_edge_cases_keywords_root_array_empty_structures_and_204(tmp_path: Path) -> None:
    exchanges = [
        ExchangeRecord(
            id=1,
            session_id="edge",
            seq=1,
            timestamp="2026-12-30T00:00:00Z",
            method="GET",
            scheme="https",
            host="edge.example",
            port=443,
            path="/api/feed",
            query_params=[("tag", "a"), ("tag", "b")],
            request_headers=[("Accept", "application/json")],
            status_code=200,
            response_content_type="application/json",
            response_body_text=json.dumps(
                [
                    {
                        "from": "alice",
                        "class": "news",
                        "global": True,
                        "type": "post",
                        "emptyList": [],
                        "emptyObj": {},
                    }
                ]
            ),
        ),
        ExchangeRecord(
            id=2,
            session_id="edge",
            seq=2,
            timestamp="2026-12-30T00:00:01Z",
            method="DELETE",
            scheme="https",
            host="edge.example",
            port=443,
            path="/api/feed/42",
            request_headers=[],
            status_code=204,
            response_content_type=None,
            response_body_text=None,
        ),
    ]

    spec = analyze_session(exchanges, session_id="edge", allow_domains=["edge.example"])
    out_dir = tmp_path / "edge_gen"
    gen = generate_client(spec, out_dir, run_ruff=True)
    assert gen.ruff_applied is True

    models_src = (out_dir / "models.py").read_text(encoding="utf-8")
    client_src = (out_dir / "client.py").read_text(encoding="utf-8")

    assert "from_: str = Field(alias=" in models_src
    assert "class_: str = Field(alias=" in models_src
    assert "global_: bool = Field(alias=" in models_src
    assert "empty_list: list[Any]" in models_src
    assert "TypeAdapter(list[" in client_src
    assert "-> None:" in client_src
