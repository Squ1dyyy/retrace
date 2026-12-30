"""Tests for secret detection and header masking."""

from __future__ import annotations

from retrace.analyzer.secrets import is_secret_header, mask_headers
from retrace.models import SecretParamSpec


def test_secret_header_detection_and_safe_exclusions() -> None:
    assert is_secret_header("Authorization", "Bearer abc123")
    assert is_secret_header("Cookie", "sid=xyz")
    assert is_secret_header("X-Api-Key", "k-123")
    assert is_secret_header("X-Custom-Token", "tok")
    assert is_secret_header("X-Header", "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxIn0.signature123")

    assert not is_secret_header("Accept", "application/json")
    assert not is_secret_header("Sec-Fetch-Mode", "cors")
    assert not is_secret_header("Sec-Ch-Ua-Platform", '"Windows"')
    assert not is_secret_header("Cache-Control", "no-cache")
    assert not is_secret_header("Accept-Encoding", "gzip, deflate, br")


def test_mask_headers_preserves_order_and_never_leaks_secret_values() -> None:
    raw_headers = [
        ("Host", "api.shop.example"),
        ("X-Custom-First", "v1"),
        ("Authorization", "Bearer super-secret-jwt"),
        ("User-Agent", "Mozilla/5.0"),
        ("X-Api-Key", "secret-key-999"),
        ("Cookie", "sid=secret-cookie"),
        ("Content-Length", "42"),
    ]
    registry: dict[str, SecretParamSpec] = {}
    masked = mask_headers(raw_headers, registry)

    assert [h.name for h in masked] == [
        "X-Custom-First",
        "Authorization",
        "User-Agent",
        "X-Api-Key",
        "Cookie",
    ]

    serialized = str(masked)
    assert "super-secret-jwt" not in serialized
    assert "secret-key-999" not in serialized
    assert "secret-cookie" not in serialized

    assert set(registry.keys()) == {"auth_token", "x_api_key", "cookie"}
    assert registry["auth_token"].prefix == "Bearer "
    assert registry["auth_token"].env_var == "RETRACE_AUTH_TOKEN"
    assert registry["x_api_key"].env_var == "RETRACE_X_API_KEY"
    assert registry["cookie"].env_var == "RETRACE_COOKIE"
