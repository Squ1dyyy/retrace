"""Retrace CLI entrypoint."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.table import Table

from retrace.capture.har_importer import import_har_file
from retrace.config import DEFAULT_DB_PATH
from retrace.exceptions import RetraceError
from retrace.storage.repository import StorageRepository

app = typer.Typer(name="retrace", no_args_is_help=True)
console = Console()


@app.command("import-har")
def import_har_cmd(
    har_path: Annotated[Path, typer.Argument(help="Path to a DevTools .har file.")],
    name: Annotated[str | None, typer.Option("--name", "-n")] = None,
    db: Annotated[Path, typer.Option("--db")] = DEFAULT_DB_PATH,
) -> None:
    try:
        repo = StorageRepository(db)
        result = import_har_file(har_path=har_path, repo=repo, session_name=name)
    except RetraceError as exc:
        console.print(f"[bold red]Error:[/bold red] {exc}")
        raise typer.Exit(code=1) from exc
    console.print(f"Imported {result.session.id}: {result.imported_count} exchanges")


@app.command("sessions")
def sessions_cmd(db: Annotated[Path, typer.Option("--db")] = DEFAULT_DB_PATH) -> None:
    repo = StorageRepository(db)
    table = Table(title="Sessions")
    table.add_column("Session ID")
    table.add_column("Name")
    table.add_column("Source")
    for sess in repo.list_sessions():
        table.add_row(sess.id, sess.name, sess.source)
    console.print(table)
