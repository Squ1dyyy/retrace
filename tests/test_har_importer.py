"""Tests for SQLite storage repository and HAR 1.2 importer."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from retrace.capture.har_importer import import_har_file
from retrace.exceptions import InvalidHarError, SessionNotFoundError
from retrace.storage.repository import StorageRepository

FIXTURE_HAR = Path(__file__).parent / "fixtures" / "sample_shop.har"


def test_import_har_preserves_header_order_casing_query_and_base64(tmp_path: Path) -> None:
    db_path = tmp_path / "sessions.db"
    repo = StorageRepository(db_path)

    result = import_har_file(FIXTURE_HAR, repo, session_name="shop-test")

    assert result.session.name == "shop-test"
    assert result.session.source == "har"
    assert result.imported_count == 10
    assert result.skipped_count == 1

    exchanges = repo.get_exchanges_by_session(result.session.id)
    assert len(exchanges) == 10

    items_list = next(ex for ex in exchanges if ex.method == "GET" and ex.path == "/api/v1/items")
    assert [name for name, _ in items_list.request_headers] == [
        "X-Custom-First",
        "Accept",
        "User-Agent",
        "Authorization",
        "X-Api-Key",
        "Cookie",
    ]
    assert items_list.query_params == [("page", "1"), ("tag", "sale"), ("tag", "new")]
    assert items_list.request_cookies == [("sid", "topsecretcookie"), ("theme", "dark")]
    assert items_list.response_content_type == "application/json"

    profile = next(ex for ex in exchanges if ex.path == "/api/v1/profile")
    assert profile.response_body_text is not None
    assert json.loads(profile.response_body_text) == {"userId": 7, "name": "Alice"}

    post_item = next(ex for ex in exchanges if ex.method == "POST" and ex.path == "/api/v1/items")
    assert post_item.request_content_type == "application/json"
    assert json.loads(post_item.request_body_text or "")["title"] == "Monitor"
    assert post_item.status_code == 201


def test_latest_session_and_missing_session_errors(tmp_path: Path) -> None:
    repo = StorageRepository(tmp_path / "sessions.db")
    with pytest.raises(SessionNotFoundError):
        repo.get_session("latest")

    res = import_har_file(FIXTURE_HAR, repo, session_name="first")
    latest = repo.get_session("latest")
    assert latest.id == res.session.id

    with pytest.raises(SessionNotFoundError):
        repo.get_session("does-not-exist")


def test_invalid_har_raises(tmp_path: Path) -> None:
    repo = StorageRepository(tmp_path / "sessions.db")
    bad_file = tmp_path / "bad.har"
    bad_file.write_text('{"not_log": []}', encoding="utf-8")

    with pytest.raises(InvalidHarError):
        import_har_file(bad_file, repo)

    with pytest.raises(InvalidHarError):
        import_har_file(tmp_path / "missing.har", repo)
