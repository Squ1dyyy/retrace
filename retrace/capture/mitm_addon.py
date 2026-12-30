"""mitmdump addon that records live HTTP/HTTPS flows into Retrace's SQLite database.

Run via:
    mitmdump -s retrace/capture/mitm_addon.py \
        --set retrace_db=.retrace/sessions.db \
        --set retrace_session=<session_id> \
        [--set retrace_allow=api.example.com,*.example.com]
"""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, urlsplit

from retrace.analyzer.filters import matches_allowlist
from retrace.capture.har_importer import normalize_mime_type
from retrace.config import DEFAULT_DB_PATH
from retrace.models import ExchangeCreate
from retrace.storage.repository import StorageRepository


def _decode_header_fields(fields: Any) -> list[tuple[str, str]]:
    """Decode mitmproxy Headers.fields preserving exact wire order and original casing."""
    result: list[tuple[str, str]] = []
    if not fields:
        return result
    for raw_name, raw_val in fields:
        name = (
            raw_name.decode("latin-1", errors="replace")
            if isinstance(raw_name, (bytes, bytearray))
            else str(raw_name)
        )
        if not name or name.startswith(":"):
            continue
        val = (
            raw_val.decode("latin-1", errors="replace")
            if isinstance(raw_val, (bytes, bytearray))
            else str(raw_val)
        )
        result.append((name, val))
    return result


def _find_header_ci(headers: list[tuple[str, str]], lower_name: str) -> str | None:
    for name, value in headers:
        if name.lower() == lower_name:
            return value
    return None


def _extract_flow_cookies(request: Any) -> list[tuple[str, str]]:
    cookies = getattr(request, "cookies", None)
    if cookies is None:
        return []
    if hasattr(cookies, "fields"):
        out: list[tuple[str, str]] = []
        for k, v in cookies.fields:
            ks = (
                k.decode("latin-1", errors="replace")
                if isinstance(k, (bytes, bytearray))
                else str(k)
            )
            vs = (
                v.decode("latin-1", errors="replace")
                if isinstance(v, (bytes, bytearray))
                else str(v)
            )
            out.append((ks, vs))
        return out
    if hasattr(cookies, "items"):
        try:
            return [(str(k), str(v)) for k, v in cookies.items(multi=True)]
        except TypeError:
            return [(str(k), str(v)) for k, v in cookies.items()]
    return []


def flow_to_exchange(flow: Any, *, session_id: str, seq: int) -> ExchangeCreate:
    """Convert a mitmproxy HTTPFlow into an ExchangeCreate record."""
    req = flow.request
    resp = flow.response

    raw_path = str(getattr(req, "path", "/") or "/")
    parsed = urlsplit(raw_path)
    path = parsed.path or "/"
    query_params = parse_qsl(parsed.query, keep_blank_values=True)

    req_headers = _decode_header_fields(getattr(req.headers, "fields", []))
    resp_headers = _decode_header_fields(getattr(resp.headers, "fields", []))
    req_cookies = _extract_flow_cookies(req)

    req_ct = normalize_mime_type(_find_header_ci(req_headers, "content-type"))
    resp_ct = normalize_mime_type(_find_header_ci(resp_headers, "content-type"))

    req_body: bytes | None = req.get_content(strict=False)
    if req_body == b"":
        req_body = None
    req_body_text: str | None = req.get_text(strict=False)
    if req_body_text == "":
        req_body_text = None

    resp_body: bytes | None = resp.get_content(strict=False)
    if resp_body == b"":
        resp_body = None
    resp_body_text: str | None = resp.get_text(strict=False)
    if resp_body_text == "":
        resp_body_text = None

    ts_start = getattr(req, "timestamp_start", None)
    ts_end = getattr(resp, "timestamp_end", None)
    if isinstance(ts_start, (int, float)):
        timestamp = datetime.fromtimestamp(ts_start, tz=UTC).isoformat().replace("+00:00", "Z")
    else:
        timestamp = datetime.now(UTC).isoformat().replace("+00:00", "Z")

    duration_ms: int | None = None
    if (
        isinstance(ts_start, (int, float))
        and isinstance(ts_end, (int, float))
        and ts_end >= ts_start
    ):
        duration_ms = int(round((ts_end - ts_start) * 1000))

    scheme = str(getattr(req, "scheme", "https") or "https").lower()
    host = str(getattr(req, "pretty_host", None) or getattr(req, "host", "")).lower()
    port = int(getattr(req, "port", 443 if scheme == "https" else 80))

    return ExchangeCreate(
        session_id=session_id,
        seq=seq,
        timestamp=timestamp,
        method=str(req.method).upper(),
        scheme=scheme,
        host=host,
        port=port,
        path=path,
        query_params=query_params,
        request_headers=req_headers,
        request_cookies=req_cookies,
        request_content_type=req_ct,
        request_body=req_body,
        request_body_text=req_body_text,
        http_version=str(
            getattr(resp, "http_version", None) or getattr(req, "http_version", "") or ""
        ),
        status_code=int(resp.status_code),
        response_headers=resp_headers,
        response_content_type=resp_ct,
        response_body=resp_body,
        response_body_text=resp_body_text,
        duration_ms=duration_ms,
    )


class RetraceMitmAddon:
    """mitmproxy addon writing HTTP exchanges directly into Retrace's SQLite DB."""

    def __init__(
        self,
        *,
        db_path: Path | None = None,
        session_id: str | None = None,
        allow_domains: list[str] | None = None,
    ) -> None:
        self._db_path: Path = db_path or DEFAULT_DB_PATH
        self._session_id: str | None = session_id
        self._allow_domains: list[str] = list(allow_domains or [])
        self._repo: StorageRepository | None = None
        self._seq: int = 0

    def load(self, loader: Any) -> None:
        loader.add_option(
            name="retrace_db",
            typespec=str,
            default=str(DEFAULT_DB_PATH),
            help="Path to Retrace SQLite database.",
        )
        loader.add_option(
            name="retrace_session",
            typespec=str,
            default="",
            help="Target Retrace session ID.",
        )
        loader.add_option(
            name="retrace_allow",
            typespec=str,
            default="",
            help="Optional comma-separated domain allowlist for live capture.",
        )

    def configure(self, updated: set[str]) -> None:
        from mitmproxy import ctx

        if any(k in updated for k in ("retrace_db", "retrace_session", "retrace_allow")):
            self._db_path = Path(ctx.options.retrace_db)
            raw_session = str(ctx.options.retrace_session).strip()
            self._session_id = raw_session or None
            raw_allow = str(ctx.options.retrace_allow).strip()
            self._allow_domains = [d.strip() for d in raw_allow.split(",") if d.strip()]
            self._repo = None

    def _ensure_ready(self) -> tuple[StorageRepository, str]:
        if self._repo is None:
            self._repo = StorageRepository(self._db_path)
            if self._session_id:
                try:
                    self._repo.get_session(self._session_id)
                except Exception:
                    self._repo.create_session(
                        name=self._session_id,
                        source="mitmproxy",
                        session_id=self._session_id,
                    )
            else:
                sess = self._repo.create_session(name="mitmproxy-live", source="mitmproxy")
                self._session_id = sess.id
            self._seq = self._repo.get_next_seq(self._session_id) - 1
        assert self._session_id is not None
        return self._repo, self._session_id

    def response(self, flow: Any) -> None:
        if getattr(flow, "response", None) is None:
            return
        host = str(
            getattr(flow.request, "pretty_host", None) or getattr(flow.request, "host", "")
        ).lower()
        if self._allow_domains and not matches_allowlist(host, self._allow_domains):
            return

        repo, session_id = self._ensure_ready()
        self._seq += 1
        exchange = flow_to_exchange(flow, session_id=session_id, seq=self._seq)
        repo.insert_exchange(exchange)


addons = [RetraceMitmAddon()]
