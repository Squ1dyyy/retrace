"""HAR 1.2 importer into SQLite storage."""

from __future__ import annotations

import base64
import json
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, urlencode, urlsplit

from retrace.exceptions import InvalidHarError
from retrace.models import ExchangeCreate, SessionRecord
from retrace.storage.repository import StorageRepository


@dataclass(slots=True)
class HostSummary:
    host: str
    total_requests: int = 0
    json_responses: int = 0


@dataclass(slots=True)
class HarImportResult:
    session: SessionRecord
    imported_count: int
    skipped_count: int
    host_summaries: list[HostSummary]


def normalize_mime_type(raw: str | None) -> str | None:
    """Extract lowercase MIME type without parameters like '; charset=utf-8'."""
    if not raw:
        return None
    mime = raw.split(";", 1)[0].strip().lower()
    return mime or None


def _is_text_mime(mime: str | None) -> bool:
    if not mime:
        return True
    if mime.startswith("text/"):
        return True
    return (
        mime
        in {
            "application/json",
            "application/ld+json",
            "application/problem+json",
            "application/vnd.api+json",
            "application/xml",
            "application/xhtml+xml",
            "application/x-www-form-urlencoded",
            "application/javascript",
            "application/graphql",
        }
        or mime.endswith("+json")
        or mime.endswith("+xml")
    )


def _extract_headers(raw_headers: Any) -> list[tuple[str, str]]:
    """Extract headers preserving exact order and casing, stripping HTTP/2 pseudo-headers."""
    if not isinstance(raw_headers, list):
        return []
    result: list[tuple[str, str]] = []
    for item in raw_headers:
        if not isinstance(item, dict):
            continue
        name = item.get("name")
        value = item.get("value", "")
        if not isinstance(name, str) or not name:
            continue
        if name.startswith(":"):
            continue
        result.append((name, str(value) if value is not None else ""))
    return result


def _find_header_value(headers: list[tuple[str, str]], target_lower: str) -> str | None:
    for name, value in headers:
        if name.lower() == target_lower:
            return value
    return None


def _extract_cookies(raw_cookies: Any) -> list[tuple[str, str]]:
    if not isinstance(raw_cookies, list):
        return []
    result: list[tuple[str, str]] = []
    for item in raw_cookies:
        if not isinstance(item, dict):
            continue
        name = item.get("name")
        value = item.get("value", "")
        if isinstance(name, str) and name:
            result.append((name, str(value) if value is not None else ""))
    return result


def _extract_query_params(url_query: str, raw_query_string: Any) -> list[tuple[str, str]]:
    if url_query:
        return parse_qsl(url_query, keep_blank_values=True)
    if isinstance(raw_query_string, list):
        params: list[tuple[str, str]] = []
        for item in raw_query_string:
            if isinstance(item, dict) and isinstance(item.get("name"), str):
                params.append((item["name"], str(item.get("value", ""))))
        return params
    return []


def _extract_request_body(
    request_data: dict[str, Any], request_headers: list[tuple[str, str]]
) -> tuple[str | None, bytes | None, str | None]:
    post_data = request_data.get("postData")
    header_ct = normalize_mime_type(_find_header_value(request_headers, "content-type"))
    if not isinstance(post_data, dict):
        return header_ct, None, None

    content_type = normalize_mime_type(post_data.get("mimeType")) or header_ct
    text = post_data.get("text")
    encoding = post_data.get("encoding")

    if isinstance(text, str):
        if encoding == "base64":
            try:
                raw_bytes = base64.b64decode(text)
            except Exception:
                raw_bytes = text.encode("utf-8", errors="replace")
            decoded_text = (
                raw_bytes.decode("utf-8", errors="replace") if _is_text_mime(content_type) else None
            )
            return content_type, raw_bytes, decoded_text
        return content_type, text.encode("utf-8"), text

    params = post_data.get("params")
    if isinstance(params, list) and params:
        pairs = [
            (str(p.get("name", "")), str(p.get("value", "")))
            for p in params
            if isinstance(p, dict) and p.get("name") is not None
        ]
        encoded = urlencode(pairs)
        return content_type or "application/x-www-form-urlencoded", encoded.encode("utf-8"), encoded

    return content_type, None, None


def _extract_response_body(
    response_data: dict[str, Any], response_headers: list[tuple[str, str]]
) -> tuple[str | None, bytes | None, str | None]:
    content = response_data.get("content")
    header_ct = normalize_mime_type(_find_header_value(response_headers, "content-type"))
    if not isinstance(content, dict):
        return header_ct, None, None

    content_type = normalize_mime_type(content.get("mimeType")) or header_ct
    text = content.get("text")
    encoding = content.get("encoding")

    if not isinstance(text, str):
        return content_type, None, None

    if encoding == "base64":
        try:
            raw_bytes = base64.b64decode(text)
        except Exception:
            raw_bytes = text.encode("utf-8", errors="replace")
        decoded_text = (
            raw_bytes.decode("utf-8", errors="replace") if _is_text_mime(content_type) else None
        )
        return content_type, raw_bytes, decoded_text

    return content_type, text.encode("utf-8"), text


def _is_json_response(content_type: str | None, body_text: str | None) -> bool:
    if content_type and (content_type == "application/json" or content_type.endswith("+json")):
        return True
    if body_text:
        stripped = body_text.strip()
        if (stripped.startswith("{") and stripped.endswith("}")) or (
            stripped.startswith("[") and stripped.endswith("]")
        ):
            try:
                json.loads(stripped)
                return True
            except json.JSONDecodeError:
                return False
    return False


def import_har_file(
    har_path: Path,
    repo: StorageRepository,
    session_name: str | None = None,
) -> HarImportResult:
    """Parse a HAR 1.2 file and persist all valid exchanges in a single SQLite transaction."""
    path = Path(har_path)
    if not path.is_file():
        raise InvalidHarError(f"HAR file not found: {path}")

    try:
        raw_text = path.read_text(encoding="utf-8-sig")
        data = json.loads(raw_text)
    except Exception as exc:
        raise InvalidHarError(f"Failed to parse HAR JSON from '{path}': {exc}") from exc

    if not isinstance(data, dict) or not isinstance(data.get("log"), dict):
        raise InvalidHarError("Invalid HAR structure: missing top-level 'log' object.")

    entries = data["log"].get("entries")
    if not isinstance(entries, list):
        raise InvalidHarError("Invalid HAR structure: 'log.entries' must be a list.")

    name = session_name or path.stem
    session = repo.create_session(
        name=name,
        source="har",
        source_meta={"har_path": str(path.resolve())},
    )

    exchanges: list[ExchangeCreate] = []
    skipped_count = 0
    host_map: dict[str, HostSummary] = {}
    seq = 0

    for entry in entries:
        if not isinstance(entry, dict):
            skipped_count += 1
            continue

        req = entry.get("request")
        resp = entry.get("response")
        if not isinstance(req, dict) or not isinstance(resp, dict):
            skipped_count += 1
            continue

        status_raw = resp.get("status")
        if not isinstance(status_raw, int) or status_raw <= 0:
            skipped_count += 1
            continue

        url = req.get("url")
        method = req.get("method")
        if not isinstance(url, str) or not url or not isinstance(method, str) or not method:
            skipped_count += 1
            continue

        parsed = urlsplit(url)
        scheme = (parsed.scheme or "https").lower()
        host = (parsed.hostname or "").lower()
        if not host:
            skipped_count += 1
            continue

        port = parsed.port or (443 if scheme == "https" else 80)
        req_path = parsed.path or "/"
        query_params = _extract_query_params(parsed.query, req.get("queryString"))
        request_headers = _extract_headers(req.get("headers"))
        request_cookies = _extract_cookies(req.get("cookies"))
        req_ct, req_body, req_body_text = _extract_request_body(req, request_headers)

        response_headers = _extract_headers(resp.get("headers"))
        resp_ct, resp_body, resp_body_text = _extract_response_body(resp, response_headers)

        started = entry.get("startedDateTime")
        timestamp = (
            started
            if isinstance(started, str) and started
            else datetime.now(UTC).isoformat().replace("+00:00", "Z")
        )
        http_version = resp.get("httpVersion") or req.get("httpVersion")
        time_val = entry.get("time")
        duration_ms = int(round(time_val)) if isinstance(time_val, (int, float)) else None

        seq += 1
        exchanges.append(
            ExchangeCreate(
                session_id=session.id,
                seq=seq,
                timestamp=timestamp,
                method=method.upper(),
                scheme=scheme,
                host=host,
                port=port,
                path=req_path,
                query_params=query_params,
                request_headers=request_headers,
                request_cookies=request_cookies,
                request_content_type=req_ct,
                request_body=req_body,
                request_body_text=req_body_text,
                http_version=str(http_version) if http_version else None,
                status_code=status_raw,
                response_headers=response_headers,
                response_content_type=resp_ct,
                response_body=resp_body,
                response_body_text=resp_body_text,
                duration_ms=duration_ms,
            )
        )

        summary = host_map.setdefault(host, HostSummary(host=host))
        summary.total_requests += 1
        if _is_json_response(resp_ct, resp_body_text):
            summary.json_responses += 1

    repo.insert_exchanges_bulk(exchanges)
    summaries = sorted(host_map.values(), key=lambda s: (-s.total_requests, s.host))
    return HarImportResult(
        session=session,
        imported_count=len(exchanges),
        skipped_count=skipped_count,
        host_summaries=summaries,
    )
