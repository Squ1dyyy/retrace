"""Jinja2 code generator with ruff formatting and syntax verification."""

from __future__ import annotations

import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

from retrace.exceptions import CodegenError
from retrace.models import ClientSpecIR

_TEMPLATES_DIR = Path(__file__).parent / "templates"


@dataclass(slots=True)
class GeneratedResult:
    """Summary of generated Python client artifacts."""

    out_dir: Path
    files: list[Path]
    model_count: int
    endpoint_count: int
    env_vars: list[str]
    ruff_applied: bool


def _find_ruff_executable() -> str | None:
    """Locate ruff binary inside current venv first, then PATH."""
    exe_dir = Path(sys.executable).parent
    for candidate_name in ("ruff.exe", "ruff"):
        candidate = exe_dir / candidate_name
        if candidate.is_file():
            return str(candidate)
    return shutil.which("ruff")


def _run_ruff(files: list[Path]) -> bool:
    ruff_bin = _find_ruff_executable()
    if not ruff_bin:
        return False

    str_files = [str(f) for f in files]
    check_proc = subprocess.run(
        [ruff_bin, "check", "--fix", "--quiet", *str_files],
        capture_output=True,
        text=True,
        check=False,
    )
    if check_proc.returncode not in (0, 1):
        raise CodegenError(f"ruff check failed: {check_proc.stderr or check_proc.stdout}")

    fmt_proc = subprocess.run(
        [ruff_bin, "format", "--quiet", *str_files],
        capture_output=True,
        text=True,
        check=False,
    )
    if fmt_proc.returncode != 0:
        raise CodegenError(f"ruff format failed: {fmt_proc.stderr or fmt_proc.stdout}")

    return True


def _verify_syntax(files: list[Path]) -> None:
    for file_path in files:
        source = file_path.read_text(encoding="utf-8")
        try:
            compile(source, str(file_path), "exec")
        except SyntaxError as exc:
            raise CodegenError(
                f"Generated file '{file_path.name}' contains a syntax error: {exc}"
            ) from exc


def generate_client(
    spec: ClientSpecIR,
    out_dir: Path,
    *,
    single_file: bool = False,
    run_ruff: bool = True,
) -> GeneratedResult:
    """Render models.py and client.py (or a single client.py) from ClientSpecIR."""
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)

    env = Environment(
        loader=FileSystemLoader(str(_TEMPLATES_DIR)),
        keep_trailing_newline=True,
        autoescape=False,
    )
    env.filters["pyrepr"] = repr

    referenced_models: set[str] = set()
    for ep in spec.endpoints:
        if ep.request_body_model:
            referenced_models.add(ep.request_body_model)
        if ep.response_model:
            referenced_models.add(ep.response_model)
    imported_model_names = sorted(referenced_models)

    written_files: list[Path] = []
    if not single_file:
        init_path = target_dir / "__init__.py"
        init_src = (
            f'"""Auto-generated Retrace client package."""\n\n'
            f"from .client import {spec.client_class_name}\n\n"
            f'__all__ = ["{spec.client_class_name}"]\n'
        )
        init_path.write_text(init_src, encoding="utf-8")
        written_files.append(init_path)

        models_tpl = env.get_template("models.py.j2")
        models_src = models_tpl.render(spec=spec)
        models_path = target_dir / "models.py"
        models_path.write_text(models_src, encoding="utf-8")
        written_files.append(models_path)

    client_tpl = env.get_template("client.py.j2")
    client_src = client_tpl.render(
        spec=spec,
        single_file=single_file,
        imported_model_names=imported_model_names,
    )
    client_path = target_dir / "client.py"
    client_path.write_text(client_src, encoding="utf-8")
    written_files.append(client_path)

    ruff_applied = False
    if run_ruff:
        ruff_applied = _run_ruff(written_files)

    _verify_syntax(written_files)

    return GeneratedResult(
        out_dir=target_dir,
        files=written_files,
        model_count=len(spec.models),
        endpoint_count=len(spec.endpoints),
        env_vars=[s.env_var for s in spec.secrets],
        ruff_applied=ruff_applied,
    )
