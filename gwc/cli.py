from pathlib import Path
from typing import Annotated
import typer

from .config import get_emails
from .core import count_repo, count_all, parse_period
from rich.console import Console
from rich.table import Table
from .commands.config import config_app



app = typer.Typer(
    name = "gwc",
    no_args_is_help=False,
)
app.add_typer(config_app, name="config")
console = Console()

def read_period(text: str):
    try:
        return parse_period(text)
    except ValueError as e:
        raise typer.BadParameter(str(e))

@app.callback()
def main_callback():
    pass

@app.command("stats")
def stats(
    period: Annotated[str, typer.Argument()] = "1d",
    root: Annotated[Path, typer.Option("--path")] = Path("."),
    all_repos: Annotated[bool, typer.Option("--all")] = False,
    explicit_path: Annotated[bool, typer.Option()] = False,
    author: Annotated[list[str] | None, typer.Option("--author")] = None,
    all_authors: Annotated[bool, typer.Option()] = False,
):
    if all_authors:
        authors = []
    else:
        authors = author or get_emails()
    if all_repos:
        repos, total_added, total_deleted = count_all(read_period(period), root, explicit_path, authors)

        table = Table("Repository", "Added", "Deleted")
        for repo, lines in repos.items():
            added = sum(a for a, _ in lines)
            deleted = sum(d for _, d in lines)
            table.add_row(repo.resolve().name, str(added), str(deleted))

        table.add_section()
        table.add_row("Total", str(total_added), str(total_deleted))
        console.print(table)
    else:
        try:
            added, deleted = count_repo(root, read_period(period), authors)
        except RuntimeError as e:
            typer.echo(f"Error: {e}\nHint: use --all to scan subfolders", err=True)
            raise typer.Exit(code=1)
        if added == 0 and deleted == 0:
            typer.echo("No changes for this period")
            return
        table = Table("Repository", "Added", "Deleted")
        table.add_row(root.resolve().name, str(added), str(deleted))
        console.print(table)