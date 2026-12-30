"""Retrace CLI entrypoint."""

import typer

app = typer.Typer(name="retrace", no_args_is_help=True)


if __name__ == "__main__":
    app()
