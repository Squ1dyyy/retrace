"""Tests for noise filtering, domain allowlist, and URL clustering."""

from __future__ import annotations

from pathlib import Path

from retrace.analyzer.clustering import cluster_exchanges
from retrace.analyzer.filters import filter_exchanges, matches_allowlist
from retrace.capture.har_importer import import_har_file
from retrace.models import ExchangeRecord
from retrace.storage.repository import StorageRepository

FIXTURE_HAR = Path(__file__).parent / "fixtures" / "sample_shop.har"


def _make_exchange(
    eid: int, path: str, method: str = "GET", host: str = "api.example.com"
) -> ExchangeRecord:
    return ExchangeRecord(
        id=eid,
        session_id="s1",
        seq=eid,
        timestamp="2026-12-30T00:00:00Z",
        method=method,
        scheme="https",
        host=host,
        port=443,
        path=path,
        status_code=200,
        response_content_type="application/json",
        response_body_text='{"ok": true}',
    )


def test_allowlist_exact_and_wildcard() -> None:
    assert matches_allowlist("api.shop.example", ["api.shop.example"])
    assert matches_allowlist("API.SHOP.EXAMPLE", ["api.shop.example"])
    assert matches_allowlist("api.shop.example", ["*.shop.example"])
    assert matches_allowlist("v2.api.shop.example", ["*.shop.example"])
    assert not matches_allowlist("shop.example", ["*.shop.example"])
    assert not matches_allowlist("analytics.tracker.io", ["*.shop.example"])


def test_filter_drops_noise_and_keeps_api_calls(tmp_path: Path) -> None:
    repo = StorageRepository(tmp_path / "sessions.db")
    res = import_har_file(FIXTURE_HAR, repo)
    exchanges = repo.get_exchanges_by_session(res.session.id)

    filtered = filter_exchanges(exchanges, allow_domains=["api.shop.example"])

    assert len(filtered) == 6
    assert all(ex.host == "api.shop.example" for ex in filtered)
    assert all(ex.method != "OPTIONS" for ex in filtered)
    assert all(not ex.path.endswith((".js", ".png")) for ex in filtered)


def test_cluster_merges_numeric_uuid_and_variable_slugs() -> None:
    exchanges = [
        _make_exchange(1, "/api/v1/items/123"),
        _make_exchange(2, "/api/v1/items/456"),
        _make_exchange(3, "/api/v1/orders/550e8400-e29b-41d4-a716-446655440000"),
        _make_exchange(4, "/api/v1/orders/660e8400-e29b-41d4-a716-446655440001"),
        _make_exchange(5, "/api/v1/products/iphone-15"),
        _make_exchange(6, "/api/v1/products/pixel-9"),
        _make_exchange(7, "/api/v1/products/galaxy-s25"),
    ]

    clusters = cluster_exchanges(exchanges)
    by_template = {c.path_template: c for c in clusters}

    assert "/api/v1/items/{item_id}" in by_template
    assert by_template["/api/v1/items/{item_id}"].path_params[0].type_expr == "int"
    assert len(by_template["/api/v1/items/{item_id}"].exchanges) == 2

    assert "/api/v1/orders/{order_id}" in by_template
    assert by_template["/api/v1/orders/{order_id}"].path_params[0].type_expr == "str"

    assert "/api/v1/products/{product_id}" in by_template
    assert len(by_template["/api/v1/products/{product_id}"].exchanges) == 3
