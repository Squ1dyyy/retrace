"""SQLite repository for sessions and HTTP exchanges."""

from __future__ import annotations

import json
import re
import sqlite3
import uuid
from collections.abc import Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Literal

from retrace.exceptions import ExchangeNotFoundError, SessionNotFoundError
from retrace.models import ExchangeCreate, ExchangeRecord, SessionRecord
from retrace.storage.db import connect, init_db


def _utc_now_iso() -> str:
    return datetime.now(UTC).isoformat().replace("+00:00", "Z")


def _slugify(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    return (slug[:24] or "session").strip("-")


def _generate_session_id(name: str) -> str:
    date_part = datetime.now(UTC).strftime("%Y%m%d")
    short_hex = uuid.uuid4().hex[:6]
    return f"{date_part}-{_slugify(name)}-{short_hex}"


def _encode_pairs(pairs: Sequence[tuple[str, str]]) -> str:
    return json.dumps([[k, v] for k, v in pairs], ensure_ascii=False)


def _decode_pairs(raw: str) -> list[tuple[str, str]]:
    data = json.loads(raw)
    return [(str(item[0]), str(item[1])) for item in data]


def _row_to_session(row: sqlite3.Row) -> SessionRecord:
    return SessionRecord(
        id=row["id"],
        name=row["name"],
        source=row["source"],
        source_meta=row["source_meta"],
        created_at=row["created_at"],
    )


def _row_to_exchange(row: sqlite3.Row) -> ExchangeRecord:
    return ExchangeRecord(
        id=row["id"],
        session_id=row["session_id"],
        seq=row["seq"],
        timestamp=row["timestamp"],
        method=row["method"],
        scheme=row["scheme"],
        host=row["host"],
        port=row["port"],
        path=row["path"],
        query_params=_decode_pairs(row["query_params_json"]),
        request_headers=_decode_pairs(row["request_headers_json"]),
        request_cookies=_decode_pairs(row["request_cookies_json"]),
        request_content_type=row["request_content_type"],
        request_body=row["request_body"],
        request_body_text=row["request_body_text"],
        http_version=row["http_version"],
        status_code=row["status_code"],
        response_headers=_decode_pairs(row["response_headers_json"]),
        response_content_type=row["response_content_type"],
        response_body=row["response_body"],
        response_body_text=row["response_body_text"],
        duration_ms=row["duration_ms"],
    )


_INSERT_EXCHANGE_SQL = """
INSERT INTO exchanges (
    session_id, seq, timestamp,
    method, scheme, host, port, path,
    query_params_json, request_headers_json, request_cookies_json,
    request_content_type, request_body, request_body_text,
    http_version, status_code, response_headers_json,
    response_content_type, response_body, response_body_text,
    duration_ms
) VALUES (
    ?, ?, ?,
    ?, ?, ?, ?, ?,
    ?, ?, ?,
    ?, ?, ?,
    ?, ?, ?,
    ?, ?, ?,
    ?
)
"""


def _exchange_params(ex: ExchangeCreate) -> tuple[Any, ...]:
    return (
        ex.session_id,
        ex.seq,
        ex.timestamp,
        ex.method,
        ex.scheme,
        ex.host,
        ex.port,
        ex.path,
        _encode_pairs(ex.query_params),
        _encode_pairs(ex.request_headers),
        _encode_pairs(ex.request_cookies),
        ex.request_content_type,
        ex.request_body,
        ex.request_body_text,
        ex.http_version,
        ex.status_code,
        _encode_pairs(ex.response_headers),
        ex.response_content_type,
        ex.response_body,
        ex.response_body_text,
        ex.duration_ms,
    )


class StorageRepository:
    """Repository wrapping SQLite operations for sessions and exchanges."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = Path(db_path)
        init_db(self.db_path)

    def _connect(self) -> sqlite3.Connection:
        return connect(self.db_path)

    def create_session(
        self,
        name: str,
        source: Literal["har", "mitmproxy"],
        source_meta: dict[str, Any] | str | None = None,
        session_id: str | None = None,
    ) -> SessionRecord:
        sid = session_id or _generate_session_id(name)
        created_at = _utc_now_iso()
        if isinstance(source_meta, dict):
            meta_str: str | None = json.dumps(source_meta, ensure_ascii=False)
        else:
            meta_str = source_meta

        conn = self._connect()
        try:
            conn.execute(
                """
                INSERT INTO sessions (id, name, source, source_meta, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (sid, name, source, meta_str, created_at),
            )
            conn.commit()
        finally:
            conn.close()

        return SessionRecord(
            id=sid,
            name=name,
            source=source,
            source_meta=meta_str,
            created_at=created_at,
        )

    def list_sessions(self) -> list[SessionRecord]:
        conn = self._connect()
        try:
            rows = conn.execute(
                "SELECT * FROM sessions ORDER BY created_at DESC, rowid DESC"
            ).fetchall()
            return [_row_to_session(r) for r in rows]
        finally:
            conn.close()

    def get_latest_session(self) -> SessionRecord:
        conn = self._connect()
        try:
            row = conn.execute(
                "SELECT * FROM sessions ORDER BY created_at DESC, rowid DESC LIMIT 1"
            ).fetchone()
            if row is None:
                raise SessionNotFoundError("No sessions found in database.")
            return _row_to_session(row)
        finally:
            conn.close()

    def get_session(self, session_id: str) -> SessionRecord:
        if session_id == "latest":
            return self.get_latest_session()
        conn = self._connect()
        try:
            row = conn.execute("SELECT * FROM sessions WHERE id = ?", (session_id,)).fetchone()
            if row is None:
                raise SessionNotFoundError(f"Session '{session_id}' not found.")
            return _row_to_session(row)
        finally:
            conn.close()

    def insert_exchange(self, exchange: ExchangeCreate) -> int:
        conn = self._connect()
        try:
            cur = conn.execute(_INSERT_EXCHANGE_SQL, _exchange_params(exchange))
            conn.commit()
            return int(cur.lastrowid or 0)
        finally:
            conn.close()

    def insert_exchanges_bulk(self, exchanges: Sequence[ExchangeCreate]) -> list[int]:
        if not exchanges:
            return []
        ids: list[int] = []
        conn = self._connect()
        try:
            for ex in exchanges:
                cur = conn.execute(_INSERT_EXCHANGE_SQL, _exchange_params(ex))
                ids.append(int(cur.lastrowid or 0))
            conn.commit()
            return ids
        finally:
            conn.close()

    def get_exchanges_by_session(self, session_id: str) -> list[ExchangeRecord]:
        session = self.get_session(session_id)
        conn = self._connect()
        try:
            rows = conn.execute(
                "SELECT * FROM exchanges WHERE session_id = ? ORDER BY seq ASC, id ASC",
                (session.id,),
            ).fetchall()
            return [_row_to_exchange(r) for r in rows]
        finally:
            conn.close()

    def get_exchange_by_id(self, exchange_id: int) -> ExchangeRecord:
        conn = self._connect()
        try:
            row = conn.execute("SELECT * FROM exchanges WHERE id = ?", (exchange_id,)).fetchone()
            if row is None:
                raise ExchangeNotFoundError(f"Exchange #{exchange_id} not found.")
            return _row_to_exchange(row)
        finally:
            conn.close()

    def count_exchanges(self, session_id: str) -> int:
        conn = self._connect()
        try:
            row = conn.execute(
                "SELECT COUNT(*) AS cnt FROM exchanges WHERE session_id = ?",
                (session_id,),
            ).fetchone()
            return int(row["cnt"]) if row is not None else 0
        finally:
            conn.close()

    def get_next_seq(self, session_id: str) -> int:
        conn = self._connect()
        try:
            row = conn.execute(
                "SELECT COALESCE(MAX(seq), 0) + 1 AS next_seq FROM exchanges WHERE session_id = ?",
                (session_id,),
            ).fetchone()
            return int(row["next_seq"]) if row is not None else 1
        finally:
            conn.close()
