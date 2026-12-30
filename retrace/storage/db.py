"""SQLite connection management and schema initialization."""

from __future__ import annotations

import sqlite3
from pathlib import Path

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS sessions (
    id              TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    source          TEXT NOT NULL,
    source_meta     TEXT,
    created_at      TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS exchanges (
    id                    INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id            TEXT NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
    seq                   INTEGER NOT NULL,
    timestamp             TEXT NOT NULL,

    method                TEXT NOT NULL,
    scheme                TEXT NOT NULL,
    host                  TEXT NOT NULL,
    port                  INTEGER NOT NULL,
    path                  TEXT NOT NULL,
    query_params_json     TEXT NOT NULL,
    request_headers_json  TEXT NOT NULL,
    request_cookies_json  TEXT NOT NULL,
    request_content_type  TEXT,
    request_body          BLOB,
    request_body_text     TEXT,

    http_version          TEXT,
    status_code           INTEGER NOT NULL,
    response_headers_json TEXT NOT NULL,
    response_content_type TEXT,
    response_body         BLOB,
    response_body_text    TEXT,
    duration_ms           INTEGER
);

CREATE INDEX IF NOT EXISTS idx_exchanges_session_host
    ON exchanges(session_id, host);

CREATE INDEX IF NOT EXISTS idx_exchanges_session_seq
    ON exchanges(session_id, seq);
"""


def connect(db_path: Path) -> sqlite3.Connection:
    """Open a SQLite connection configured with WAL mode and foreign keys."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path), timeout=30.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA foreign_keys=ON;")
    return conn


def init_db(db_path: Path) -> None:
    """Ensure the SQLite database file and schema exist."""
    conn = connect(db_path)
    try:
        conn.executescript(SCHEMA_SQL)
        conn.commit()
    finally:
        conn.close()
