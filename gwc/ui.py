from rich import box
from rich.markup import escape
from rich.table import Table


def _num(value: int) -> str:
    return f"{value:,}".replace(",", " ")


def build_table(rows: list[tuple[str, int, int]], period: str) -> Table:
    """rows: (repository, added, deleted)"""
    table = Table(
        title=f"Period: {period}",
        box=box.ROUNDED,
        header_style="bold cyan",
    )
    table.add_column("Repository")
    table.add_column("Added", justify="right", style="green", no_wrap=True)
    table.add_column("Deleted", justify="right", style="red", no_wrap=True)

    for name, added, deleted in sorted(rows, key=lambda r: (-r[1], -r[2])):
        table.add_row(escape(name), _num(added), _num(deleted))

    if len(rows) > 1:
        table.add_section()
        table.add_row(
            "Total",
            _num(sum(r[1] for r in rows)),
            _num(sum(r[2] for r in rows)),
            style="bold",
        )
    return table