"""Configuration defaults and constants for Retrace."""

from pathlib import Path

DEFAULT_DB_PATH = Path(".retrace") / "sessions.db"
DEFAULT_OUT_DIR = Path("generated")
DEFAULT_IMPERSONATE = "chrome124"
DEFAULT_PROXY_HOST = "127.0.0.1"
DEFAULT_PROXY_PORT = 8080
DEFAULT_TIMEOUT = 30.0

STATIC_EXTENSIONS: frozenset[str] = frozenset(
    {
        ".js",
        ".mjs",
        ".css",
        ".map",
        ".png",
        ".jpg",
        ".jpeg",
        ".gif",
        ".webp",
        ".svg",
        ".ico",
        ".bmp",
        ".woff",
        ".woff2",
        ".ttf",
        ".otf",
        ".eot",
        ".mp4",
        ".webm",
        ".mp3",
        ".wav",
        ".pdf",
    }
)

STATIC_MIME_PREFIXES: tuple[str, ...] = (
    "image/",
    "font/",
    "audio/",
    "video/",
)

STATIC_MIME_EXACT: frozenset[str] = frozenset(
    {
        "text/css",
        "text/javascript",
        "application/javascript",
        "application/x-javascript",
    }
)

EXCLUDED_CLIENT_HEADERS: frozenset[str] = frozenset(
    {
        "host",
        "content-length",
        "connection",
        "keep-alive",
        "proxy-connection",
        "transfer-encoding",
        "upgrade",
    }
)
