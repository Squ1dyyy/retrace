# Retrace

**Retrace** is a CLI tool that turns captured HTTP/HTTPS traffic (from browser `.har` exports or a local `mitmproxy` session) into a clean, typed async Python client powered by **`curl_cffi`** and **`Pydantic v2`** — with built-in replay verification (`verify`) to confirm your generated client actually works against the target server.

```text
.har / mitmproxy  -->  SQLite  -->  Filter & URL Clustering  -->  Schema Inference & Secret Masking  -->  models.py + client.py  -->  verify
```

---

## Features

- **Two capture modes:**
  - **HAR 1.2 import (`import-har`)** from Chrome/Edge/Firefox DevTools — fastest way to inspect APIs and generate clients without configuring certificates.
  - **Live HTTP/HTTPS proxy (`capture`)** built on `mitmdump`, recording into the exact same SQLite database while preserving **exact wire header order and casing** (`flow.request.headers.fields`), query parameters, cookies, request bodies, and decompressed responses.
- **Noise filtering & URL clustering:**
  - Strict domain allowlist (exact hosts and wildcards like `*.example.com`).
  - Drops `OPTIONS` preflights and static assets (`image/*`, `font/*`, `audio/*`, `video/*`, `text/css`, JS, and `text/html` by default).
  - Automatically merges similar paths (`/items/123` + `/items/456` -> `/items/{item_id}`, UUIDs, long hex/hash tokens, and variable slugs).
- **Recursive JSON schema inference:**
  - Merges multiple JSON responses per endpoint into a unified `Pydantic v2` schema: fields present and non-null in every sample stay required; missing or nullable fields become `T | None = None`.
  - Extracts nested objects into topologically ordered classes, handles root arrays (`list[Model]`), widens `int + float` to `float` without collapsing `bool` into `int`, and generates `Field(alias=...)` for `camelCase` or Python keywords (`from`, `class`, `global`).
- **Automatic secret masking:**
  - Detects `Authorization`, `Cookie`, `X-API-Key`, custom tokens, and JWTs — never hardcodes them in generated code.
  - Wires secrets into `Client.__init__` arguments with `os.environ.get("RETRACE_*")` fallbacks.
- **Clean code generation:**
  - Renders `models.py` and `client.py` (or `--single-file`) using `Jinja2` + `curl_cffi.requests.AsyncSession` with configurable TLS/HTTP2 `impersonate` profiles.
  - Automatically formats and lints generated files with `ruff check --fix` and `ruff format`, and validates syntax via `compile()`.
- **Replay verification (`verify`):**
  - Replays recorded exchanges directly (or executes the generated `client.py` methods with `Pydantic v2` validation) and compares HTTP status codes and top-level JSON keys against the original capture — immediately flagging `401`/`403` blocks or schema drift.

---

## Requirements

- **Python 3.11+**
- Local free port (default `8080`) if using `retrace capture`
- No external databases, Docker, or background daemons required (all sessions live in a local SQLite file `.retrace/sessions.db`).

---

## Installation

### Using `uv` (recommended)

```bash
uv venv --python 3.11
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

uv pip install -e ".[dev]"
```

### Using standard `venv` + `pip`

```bash
python -m venv .venv
# Activate .venv, then:
pip install -e ".[dev]"
```

Verify the installation:

```bash
retrace --help
```

---

## Quick Start (HAR Workflow)

### 1. Export a `.har` file from your browser
1. Open Chrome / Edge DevTools (`F12`) -> **Network** tab -> enable **Preserve log**.
2. Browse the target app so the API requests appear in the log.
3. Click **Export HAR...** (download icon) or right-click any row -> **Save all as HAR with content**.
   - *Chrome 130+ note:* Chrome strips `Cookie` and `Authorization` headers by default. If your target API requires auth, enable **DevTools Settings -> Preferences -> Network -> Allow to generate HAR with sensitive data**, then choose **Export HAR (with sensitive data)...**. Retrace masks all secrets automatically and never writes them into generated code.

### 2. Import, inspect, generate, and verify

```bash
# 1. Import HAR into local SQLite (.retrace/sessions.db)
retrace import-har capture.har --name my-api

# 2. Preview filtered/clustered endpoints and detected secret env vars
retrace inspect latest --allow api.example.com

# 3. Generate models.py and client.py
retrace generate latest --allow api.example.com --out ./generated --impersonate chrome124

# 4. Replay recorded GET requests (status + top-level JSON keys)
retrace verify latest --allow api.example.com --impersonate chrome124

# 5. Replay through the generated client + Pydantic v2 validation
retrace verify latest --allow api.example.com --client ./generated/client.py --impersonate chrome124
```

### 3. Use the generated async client

```python
import asyncio
from generated.client import ApiExampleClient


async def main() -> None:
    async with ApiExampleClient(
        impersonate="chrome124",
        auth_token="your-token",  # or set RETRACE_AUTH_TOKEN in the environment
    ) as client:
        item = await client.get_api_v1_items_by_item_id(item_id=101)
        print(item)


asyncio.run(main())
```

---

## Live Proxy Capture (`mitmproxy`)

### Desktop browser (isolated Chrome profile)

1. Start the local proxy:
   ```bash
   retrace capture --name desktop-session --port 8080 --allow api.example.com
   ```
   *(Omit `--allow` to record all domains and filter later during `inspect`/`generate`.)*
2. Launch an isolated Chrome profile pointing at the proxy (so your main browser stays untouched):
   ```powershell
   # Windows PowerShell
   & "C:\Program Files\Google\Chrome\Application\chrome.exe" `
     --user-data-dir="$env:TEMP\retrace-chrome-profile" `
     --proxy-server="127.0.0.1:8080"
   ```
3. **One-time CA setup:** open `http://mitm.it` inside the proxied browser, download the `mitmproxy` CA certificate, and install it into your OS trusted root certificates.
4. Interact with the target site, then press **`Ctrl+C`** in the terminal running `retrace capture`.
5. Run `retrace inspect latest`, `retrace generate latest`, and `retrace verify latest` as usual.

### Mobile device (iPhone on the same Wi-Fi)

1. Start capture bound to all interfaces:
   ```bash
   retrace capture --name iphone-session --host 0.0.0.0 --port 8080
   ```
2. On iPhone: **Settings -> Wi-Fi -> (i) -> Configure Proxy -> Manual** -> enter your PC's LAN IP and port `8080`.
3. Open `http://mitm.it` in Safari, install the Apple profile, then enable full trust in **Settings -> General -> About -> Certificate Trust Settings**.

> **MVP Scope Note:** Retrace targets standard HTTP/HTTPS APIs. Bypassing mobile SSL pinning, raw non-HTTP protocols, WebSocket/gRPC, and raw TLS `ClientHello` (JA3/JA4) sniffing are intentionally outside MVP scope.

---

## CLI Reference

All commands accept `--db <path>` (defaults to `.retrace/sessions.db`).

| Command | Description |
| :--- | :--- |
| `retrace import-har <file> [--name]` | Import a HAR 1.2 file into a new SQLite session and print a host summary |
| `retrace capture [--name] [--host] [--port] [--allow]` | Start `mitmdump` with Retrace's capture addon and record live traffic into SQLite |
| `retrace sessions` | List all saved capture/import sessions |
| `retrace inspect <session_id\|latest> --allow <domain>` | Preview filtered & clustered endpoints, response types, and detected secret names |
| `retrace generate <session_id\|latest> --allow <domain> [--out] [--impersonate] [--class-name] [--single-file] [--no-ruff]` | Generate typed `Pydantic v2` models and an async `curl_cffi` client |
| `retrace verify <session_id\|latest> [--allow] [--exchange-id] [--client] [--impersonate] [--proxy] [--include-mutations] [--base-url]` | Replay requests and verify HTTP status codes, top-level JSON keys, and Pydantic validation |

---

## Project Structure

```text
retrace/
├── retrace/
│   ├── cli.py                # Typer + Rich CLI entrypoint
│   ├── config.py             # Defaults, static filters, excluded headers
│   ├── exceptions.py         # Domain exceptions
│   ├── models.py             # Shared Pydantic v2 storage & IR models
│   ├── storage/              # SQLite schema & repository (WAL mode)
│   ├── capture/              # HAR 1.2 importer + mitmdump addon & runner
│   ├── analyzer/             # Filtering, URL clustering, secret masking, JSON -> IR
│   ├── codegen/              # Jinja2 templates, PEP 8 naming, ruff runner
│   └── replay/               # curl_cffi raw/generated client replay & comparator
├── tests/                    # Unit, snapshot, replay, and CLI E2E tests
└── pyproject.toml
```

---

## Development & Testing

```bash
# Run the full test suite (offline unit, codegen, localhost replay & CLI E2E tests)
pytest -v

# Lint and check formatting
ruff check .
ruff format --check .
```

---

## Roadmap (Post-MVP Ideas)

- Alternative transport templates (`httpx`, `aiohttp`) alongside `curl_cffi`
- Automatic header shrinking (delta debugging) to find minimal required headers
- Cross-request token correlation (`Set-Cookie` / JSON response -> subsequent request headers)
- Optional Web UI for browsing sessions, inspecting diffs, and exporting clients
