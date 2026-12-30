"""Retrace CLI entrypoint."""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.table import Table

from retrace.analyzer.pipeline import analyze_session
from retrace.capture.har_importer import import_har_file
from retrace.capture.proxy_runner import run_mitmdump_capture
from retrace.codegen.generator import generate_client
from retrace.config import (
    DEFAULT_DB_PATH,
    DEFAULT_IMPERSONATE,
    DEFAULT_OUT_DIR,
    DEFAULT_PROXY_HOST,
    DEFAULT_PROXY_PORT,
)
from retrace.exceptions import RetraceError
from retrace.models import ReplayComparison
from retrace.replay.runner import (
    replay_exchange_raw,
    replay_with_generated_client,
    select_exchanges_for_verify,
)
from retrace.storage.repository import StorageRepository

app = typer.Typer(
    name="retrace",
    help="Convert HAR or mitmproxy HTTP/HTTPS traffic into typed curl_cffi + Pydantic v2 clients.",
    no_args_is_help=True,
)
console = Console()


def _run_async(coro):
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    return asyncio.run(coro)


@app.command("import-har")
def import_har_cmd(
    har_path: Annotated[Path, typer.Argument(help="Path to a DevTools .har file.")],
    name: Annotated[
        str | None, typer.Option("--name", "-n", help="Human-readable session name.")
    ] = None,
    db: Annotated[Path, typer.Option("--db", help="Path to SQLite session database.")] = (
        DEFAULT_DB_PATH
    ),
) -> None:
    """Import a HAR 1.2 file into a new SQLite session."""
    try:
        repo = StorageRepository(db)
        result = import_har_file(har_path=har_path, repo=repo, session_name=name)
    except RetraceError as exc:
        console.print(f"[bold red]Error:[/bold red] {exc}")
        raise typer.Exit(code=1) from exc

    console.print(
        f"[bold green]Imported session:[/bold green] [cyan]{result.session.id}[/cyan] "
        f"({result.session.name}) — {result.imported_count} exchanges "
        f"(skipped: {result.skipped_count})"
    )

    if result.host_summaries:
        table = Table(title="Captured Hosts")
        table.add_column("Host", style="cyan")
        table.add_column("Requests", justify="right")
        table.add_column("JSON Responses", justify="right", style="green")
        for item in result.host_summaries:
            table.add_row(item.host, str(item.total_requests), str(item.json_responses))
        console.print(table)


@app.command("capture")
def capture_cmd(
    name: Annotated[
        str, typer.Option("--name", "-n", help="Human-readable session name.")
    ] = "live-capture",
    host: Annotated[
        str, typer.Option("--host", help="Proxy listen host (use 0.0.0.0 for mobile devices).")
    ] = DEFAULT_PROXY_HOST,
    port: Annotated[
        int, typer.Option("--port", "-p", help="Proxy listen port.")
    ] = DEFAULT_PROXY_PORT,
    allow: Annotated[
        list[str] | None,
        typer.Option("--allow", "-a", help="Optional domain allowlist to record (repeatable)."),
    ] = None,
    db: Annotated[Path, typer.Option("--db", help="Path to SQLite session database.")] = (
        DEFAULT_DB_PATH
    ),
) -> None:
    """Start a local HTTP/HTTPS proxy (mitmdump) and record traffic into SQLite."""
    allow_list = allow or []
    try:
        repo = StorageRepository(db)
        session = repo.create_session(
            name=name,
            source="mitmproxy",
            source_meta={"host": host, "port": port, "allow": allow_list},
        )
        console.print(
            f"[bold green]Starting proxy capture[/bold green] session=[cyan]{session.id}[/cyan] "
            f"on [bold]{host}:{port}[/bold]"
        )
        if allow_list:
            console.print(f"Allowlist filter: [cyan]{', '.join(allow_list)}[/cyan]")
        console.print(
            f"Browser hint: launch Chrome with [dim]--proxy-server={host}:{port}[/dim] "
            "and press [bold]Ctrl+C[/bold] when finished."
        )
        run_mitmdump_capture(
            db_path=db,
            session_id=session.id,
            host=host,
            port=port,
            allow_domains=allow_list,
        )
        total = repo.count_exchanges(session.id)
        console.print(
            f"[bold green]Capture stopped.[/bold green] Session [cyan]{session.id}[/cyan] "
            f"recorded [bold]{total}[/bold] exchanges."
        )
    except RetraceError as exc:
        console.print(f"[bold red]Error:[/bold red] {exc}")
        raise typer.Exit(code=1) from exc


@app.command("sessions")
def sessions_cmd(
    db: Annotated[Path, typer.Option("--db", help="Path to SQLite session database.")] = (
        DEFAULT_DB_PATH
    ),
) -> None:
    """List saved capture/import sessions."""
    repo = StorageRepository(db)
    sessions = repo.list_sessions()
    if not sessions:
        console.print("[yellow]No sessions found.[/yellow]")
        return

    table = Table(title="Sessions")
    table.add_column("Session ID", style="cyan")
    table.add_column("Name")
    table.add_column("Source", style="magenta")
    table.add_column("Exchanges", justify="right")
    table.add_column("Created At")
    for sess in sessions:
        count = repo.count_exchanges(sess.id)
        table.add_row(sess.id, sess.name, sess.source, str(count), sess.created_at)
    console.print(table)


@app.command("inspect")
def inspect_cmd(
    session_id: Annotated[str, typer.Argument(help="Session ID or 'latest'.")],
    allow: Annotated[
        list[str],
        typer.Option("--allow", "-a", help="Target domain allowlist (repeatable)."),
    ],
    include_html: Annotated[
        bool, typer.Option("--include-html", help="Include text/html responses in analysis.")
    ] = False,
    db: Annotated[Path, typer.Option("--db", help="Path to SQLite session database.")] = (
        DEFAULT_DB_PATH
    ),
) -> None:
    """Preview filtered & clustered endpoints and detected secrets before generating code."""
    try:
        repo = StorageRepository(db)
        session = repo.get_session(session_id)
        exchanges = repo.get_exchanges_by_session(session.id)
        spec = analyze_session(
            exchanges,
            session_id=session.id,
            allow_domains=allow,
            include_html=include_html,
        )
    except RetraceError as exc:
        console.print(f"[bold red]Error:[/bold red] {exc}")
        raise typer.Exit(code=1) from exc

    table = Table(title=f"Endpoints for {session.id} ({spec.base_url})")
    table.add_column("Method", style="bold magenta")
    table.add_column("Path Template", style="cyan", overflow="fold")
    table.add_column("Samples", justify="right")
    table.add_column("Statuses")
    table.add_column("Response Type", style="green", overflow="fold")
    table.add_column("Secrets Detected", style="yellow")

    for ep in spec.endpoints:
        ep_secrets = sorted({h.secret_param for h in ep.headers if h.secret_param})
        table.add_row(
            ep.method,
            ep.path_template,
            str(ep.sample_count),
            ", ".join(str(s) for s in ep.expected_status_codes),
            ep.response_type_expr,
            ", ".join(ep_secrets) if ep_secrets else "-",
        )
    console.print(table)

    if spec.secrets:
        env_list = ", ".join(f"{s.env_var} ({s.target_name})" for s in spec.secrets)
        console.print(f"[bold yellow]Detected secrets:[/bold yellow] {env_list}")


@app.command("generate")
def generate_cmd(
    session_id: Annotated[str, typer.Argument(help="Session ID or 'latest'.")],
    allow: Annotated[
        list[str],
        typer.Option("--allow", "-a", help="Target domain allowlist (repeatable)."),
    ],
    out: Annotated[Path, typer.Option("--out", "-o", help="Output directory.")] = DEFAULT_OUT_DIR,
    impersonate: Annotated[
        str, typer.Option("--impersonate", help="curl_cffi TLS/HTTP2 impersonate profile.")
    ] = DEFAULT_IMPERSONATE,
    class_name: Annotated[
        str | None, typer.Option("--class-name", help="Override generated client class name.")
    ] = None,
    single_file: Annotated[
        bool,
        typer.Option("--single-file", help="Combine models and client into a single client.py."),
    ] = False,
    no_ruff: Annotated[
        bool, typer.Option("--no-ruff", help="Skip ruff check --fix and ruff format.")
    ] = False,
    include_html: Annotated[
        bool, typer.Option("--include-html", help="Include text/html responses in analysis.")
    ] = False,
    db: Annotated[Path, typer.Option("--db", help="Path to SQLite session database.")] = (
        DEFAULT_DB_PATH
    ),
) -> None:
    """Generate typed Pydantic v2 models and async curl_cffi client from a session."""
    try:
        repo = StorageRepository(db)
        session = repo.get_session(session_id)
        exchanges = repo.get_exchanges_by_session(session.id)
        spec = analyze_session(
            exchanges,
            session_id=session.id,
            allow_domains=allow,
            impersonate=impersonate,
            class_name=class_name,
            include_html=include_html,
        )
        gen = generate_client(
            spec,
            out_dir=out,
            single_file=single_file,
            run_ruff=not no_ruff,
        )
    except RetraceError as exc:
        console.print(f"[bold red]Error:[/bold red] {exc}")
        raise typer.Exit(code=1) from exc

    console.print(
        f"[bold green]Generated client[/bold green] [cyan]{spec.client_class_name}[/cyan] "
        f"({gen.endpoint_count} endpoints, {gen.model_count} models) in [bold]{gen.out_dir}[/bold]"
    )
    for file_path in gen.files:
        console.print(f"  • {file_path}")
    if gen.env_vars:
        console.print(
            "[bold yellow]Required/optional secret env vars:[/bold yellow] "
            + ", ".join(gen.env_vars)
        )


@app.command("verify")
def verify_cmd(
    session_id: Annotated[str, typer.Argument(help="Session ID or 'latest'.")],
    allow: Annotated[
        list[str] | None,
        typer.Option("--allow", "-a", help="Target domain allowlist (repeatable)."),
    ] = None,
    exchange_id: Annotated[
        int | None, typer.Option("--exchange-id", help="Replay a specific exchange ID from SQLite.")
    ] = None,
    impersonate: Annotated[
        str, typer.Option("--impersonate", help="curl_cffi impersonate profile.")
    ] = DEFAULT_IMPERSONATE,
    client: Annotated[
        Path | None,
        typer.Option(
            "--client", help="Path to generated client.py to verify generated methods + Pydantic."
        ),
    ] = None,
    proxy: Annotated[
        str | None, typer.Option("--proxy", help="Optional outbound proxy URL.")
    ] = None,
    include_mutations: Annotated[
        bool,
        typer.Option(
            "--include-mutations",
            help="Also replay POST/PUT/PATCH/DELETE endpoints (default is safe GET-only).",
        ),
    ] = False,
    base_url: Annotated[
        str | None,
        typer.Option(
            "--base-url", help="Override target base URL (useful for local staging/mock)."
        ),
    ] = None,
    db: Annotated[Path, typer.Option("--db", help="Path to SQLite session database.")] = (
        DEFAULT_DB_PATH
    ),
) -> None:
    """Replay recorded requests (or generated client methods) and verify status & JSON keys."""
    if exchange_id is None and not allow:
        console.print("[bold red]Error:[/bold red] Provide either --allow or --exchange-id.")
        raise typer.Exit(code=1)

    try:
        repo = StorageRepository(db)
        session = repo.get_session(session_id)

        async def _execute() -> list[ReplayComparison]:
            if client is not None:
                all_ex = repo.get_exchanges_by_session(session.id)
                target_allow = allow or [repo.get_exchange_by_id(exchange_id).host]  # type: ignore[arg-type]
                spec = analyze_session(
                    all_ex,
                    session_id=session.id,
                    allow_domains=target_allow,
                    impersonate=impersonate,
                )
                ex_by_id = {ex.id: ex for ex in all_ex}
                results: list[ReplayComparison] = []
                for ep in spec.endpoints:
                    if exchange_id is not None:
                        if exchange_id not in ep.sample_exchange_ids:
                            continue
                        chosen = ex_by_id[exchange_id]
                    else:
                        if not include_mutations and ep.method.upper() != "GET":
                            continue
                        ok_ids = [
                            eid
                            for eid in ep.sample_exchange_ids
                            if 200 <= ex_by_id[eid].status_code < 300
                        ]
                        chosen = ex_by_id[ok_ids[-1] if ok_ids else ep.sample_exchange_ids[-1]]
                    results.append(
                        await replay_with_generated_client(
                            client_path=client,
                            endpoint=ep,
                            exchange=chosen,
                            impersonate=impersonate,
                            proxy=proxy,
                            base_url_override=base_url,
                        )
                    )
                return results

            if exchange_id is not None:
                targets = [repo.get_exchange_by_id(exchange_id)]
            else:
                all_ex = repo.get_exchanges_by_session(session.id)
                targets = select_exchanges_for_verify(
                    all_ex,
                    allow or [],
                    include_mutations=include_mutations,
                )

            return [
                await replay_exchange_raw(
                    ex,
                    impersonate=impersonate,
                    proxy=proxy,
                    base_url_override=base_url,
                )
                for ex in targets
            ]

        comparisons = _run_async(_execute())
    except RetraceError as exc:
        console.print(f"[bold red]Error:[/bold red] {exc}")
        raise typer.Exit(code=1) from exc

    if not comparisons:
        console.print("[yellow]No exchanges selected for verification.[/yellow]")
        raise typer.Exit(code=1)

    table = Table(title=f"Replay Verification ({session.id})")
    table.add_column("ID", justify="right")
    table.add_column("Method", style="magenta")
    table.add_column("URL", style="cyan", overflow="fold")
    table.add_column("Status")
    table.add_column("JSON Keys", overflow="fold")
    table.add_column("Result")

    all_passed = True
    for comp in comparisons:
        if not comp.passed:
            all_passed = False
        status_str = f"{comp.original_status} -> {comp.replay_status}"
        if comp.json_checked:
            if comp.keys_match:
                keys_str = "[green]match[/green]"
            else:
                parts: list[str] = []
                if comp.missing_keys:
                    parts.append(f"-{comp.missing_keys}")
                if comp.extra_keys:
                    parts.append(f"+{comp.extra_keys}")
                keys_str = "[red]" + " ".join(parts) + "[/red]"
        else:
            keys_str = "-"

        if comp.passed:
            result_str = "[bold green]PASS[/bold green]"
        elif comp.auth_blocked:
            result_str = "[bold red]FAIL (AUTH/BLOCK 401/403)[/bold red]"
        elif comp.error:
            result_str = f"[bold red]FAIL[/bold red] ({comp.error[:60]})"
        else:
            result_str = "[bold red]FAIL[/bold red]"

        table.add_row(
            str(comp.exchange_id),
            comp.method,
            comp.url,
            status_str,
            keys_str,
            result_str,
        )
    console.print(table)

    if any(c.auth_blocked for c in comparisons):
        console.print(
            "[yellow]Hint:[/yellow] One or more requests returned 401/403. "
            "Check that tokens/cookies are still valid or try another --impersonate profile."
        )

    if not all_passed:
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
