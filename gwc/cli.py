from pathlib import Path
from typing import Annotated
import typer
from .core import count_repo, today_all, parse_period
from rich.console import Console
from rich.table import Table


app = typer.Typer(
    name = "gwc",
    no_args_is_help=False,
)
console = Console()

def read_period(text: str):
    try:
        return parse_period(text)
    except ValueError as e:
        raise typer.BadParameter(str(e))


@app.command("today")
def today(
    period: Annotated[str, typer.Argument()] = "1d",
    repo_path: Annotated[Path, typer.Option("--path")] = Path("."),
):
    added, deleted = count_repo(repo_path, read_period(period))

    table = Table("Repository", "Added", "Deleted")
    table.add_row(repo_path.resolve().name, str(added), str(deleted))
    console.print(table)


@app.command("today-all")
def today_all_cmd(
    period: Annotated[str, typer.Argument()] = "1d",
    root: Annotated[Path, typer.Option("--path")] = Path("."),
    explicit_path: Annotated[bool, typer.Option()] = False,
):
    repos, total_added, total_deleted = today_all(read_period(period), root, explicit_path)

    table = Table("Repository", "Added", "Deleted")
    for repo, stats in repos.items():
        added = sum(a for a, _ in stats)
        deleted = sum(d for _, d in stats)
        table.add_row(repo.resolve().name, str(added), str(deleted))

    table.add_section()
    table.add_row("Total", str(total_added), str(total_deleted))
    console.print(table)
