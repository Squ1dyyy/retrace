"""Subprocess wrapper to launch mitmdump with Retrace's capture addon."""

from __future__ import annotations

import shutil
import subprocess
import sys
from collections.abc import Sequence
from pathlib import Path

from retrace.exceptions import RetraceError

ADDON_PATH = Path(__file__).parent / "mitm_addon.py"


def find_mitmdump_executable() -> str:
    """Locate mitmdump executable inside the current Python environment or PATH."""
    exe_dir = Path(sys.executable).parent
    for name in ("mitmdump.exe", "mitmdump"):
        candidate = exe_dir / name
        if candidate.is_file():
            return str(candidate)
    found = shutil.which("mitmdump")
    if found:
        return found
    raise RetraceError(
        "mitmdump executable not found. "
        "Make sure 'mitmproxy' is installed in the active environment."
    )


def build_mitmdump_command(
    *,
    db_path: Path,
    session_id: str,
    host: str,
    port: int,
    allow_domains: Sequence[str] = (),
) -> list[str]:
    """Build the mitmdump CLI argument list for capturing into a Retrace session."""
    mitmdump_bin = find_mitmdump_executable()
    cmd = [
        mitmdump_bin,
        "--listen-host",
        host,
        "--listen-port",
        str(port),
        "-s",
        str(ADDON_PATH.resolve()),
        "--set",
        f"retrace_db={db_path.resolve()}",
        "--set",
        f"retrace_session={session_id}",
    ]
    if allow_domains:
        cmd.extend(["--set", f"retrace_allow={','.join(allow_domains)}"])
    return cmd


def run_mitmdump_capture(
    *,
    db_path: Path,
    session_id: str,
    host: str,
    port: int,
    allow_domains: Sequence[str] = (),
) -> int:
    """Run mitmdump until interrupted (Ctrl+C) and return its exit code."""
    cmd = build_mitmdump_command(
        db_path=db_path,
        session_id=session_id,
        host=host,
        port=port,
        allow_domains=allow_domains,
    )
    proc = subprocess.Popen(cmd)
    try:
        return proc.wait()
    except KeyboardInterrupt:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
        return 0
