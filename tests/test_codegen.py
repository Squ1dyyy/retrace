"""Tests for Jinja2 code generation, ruff compliance, and Pydantic v2 validation."""

from __future__ import annotations

import importlib
import json
import subprocess
import sys
from pathlib import Path

from retrace.analyzer.pipeline import analyze_session
from retrace.capture.har_importer import import_har_file
from retrace.codegen.generator import _find_ruff_executable, generate_client
from retrace.storage.repository import StorageRepository

FIXTURE_HAR = Path(__file__).parent / "fixtures" / "sample_shop.har"


def test_generate_two_files_passes_ruff_imports_and_validates_fixture(tmp_path: Path) -> None:
    repo = StorageRepository(tmp_path / "sessions.db")
    imported = import_har_file(FIXTURE_HAR, repo, session_name="shop")
    exchanges = repo.get_exchanges_by_session(imported.session.id)

    client_spec = analyze_session(
        exchanges,
        session_id=imported.session.id,
        allow_domains=["api.shop.example"],
        impersonate="chrome124",
    )

    out_dir = tmp_path / "generated"
    gen = generate_client(client_spec, out_dir, single_file=False, run_ruff=True)

    assert gen.ruff_applied is True
    assert (out_dir / "__init__.py").is_file()
    assert (out_dir / "models.py").is_file()
    assert (out_dir / "client.py").is_file()

    models_code = (out_dir / "models.py").read_text(encoding="utf-8")
    client_code = (out_dir / "client.py").read_text(encoding="utf-8")

    assert "from .models import" in client_code
    assert "except ImportError:" not in client_code

    for raw_secret in ("super-secret-jwt-token", "live-api-key-999", "topsecretcookie"):
        assert raw_secret not in client_code
        assert raw_secret not in models_code

    assert "RETRACE_AUTH_TOKEN" in client_code
    assert "RETRACE_X_API_KEY" in client_code
    assert "RETRACE_COOKIE" in client_code

    ruff_bin = _find_ruff_executable()
    assert ruff_bin is not None
    proc = subprocess.run(
        [
            ruff_bin,
            "check",
            str(out_dir / "__init__.py"),
            str(out_dir / "models.py"),
            str(out_dir / "client.py"),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr

    sys.path.insert(0, str(tmp_path))
    try:
        pkg_mod = importlib.import_module("generated")
        models_mod = importlib.import_module("generated.models")
        client_mod = importlib.import_module("generated.client")

        assert getattr(pkg_mod, client_spec.client_class_name) is getattr(
            client_mod, client_spec.client_class_name
        )
        client_cls = getattr(client_mod, client_spec.client_class_name)
        client = client_cls(auth_token="tok-123", x_api_key="k-1", cookie="sid=abc")
        assert client.impersonate == "chrome124"
        assert client.auth_token == "tok-123"

        item_ep = next(
            ep
            for ep in client_spec.endpoints
            if ep.method == "GET" and ep.path_template == "/api/v1/items/{item_id}"
        )
        assert item_ep.response_model is not None
        item_model_cls = getattr(models_mod, item_ep.response_model)

        for ex in exchanges:
            if ex.method == "GET" and ex.path in ("/api/v1/items/101", "/api/v1/items/202"):
                parsed = item_model_cls.model_validate(json.loads(ex.response_body_text or "{}"))
                assert parsed.id in (101, 202)
    finally:
        sys.path.remove(str(tmp_path))
        for mod_key in ("generated", "generated.models", "generated.client"):
            sys.modules.pop(mod_key, None)


def test_generate_single_file_is_valid_and_deterministic(tmp_path: Path) -> None:
    repo = StorageRepository(tmp_path / "sessions.db")
    imported = import_har_file(FIXTURE_HAR, repo, session_name="shop")
    exchanges = repo.get_exchanges_by_session(imported.session.id)

    client_spec = analyze_session(
        exchanges,
        session_id=imported.session.id,
        allow_domains=["api.shop.example"],
    )

    out1 = tmp_path / "out1"
    out2 = tmp_path / "out2"
    generate_client(client_spec, out1, single_file=True, run_ruff=True)
    generate_client(client_spec, out2, single_file=True, run_ruff=True)

    assert not (out1 / "models.py").exists()
    assert (out1 / "client.py").is_file()
    assert (out1 / "client.py").read_text(encoding="utf-8") == (out2 / "client.py").read_text(
        encoding="utf-8"
    )
