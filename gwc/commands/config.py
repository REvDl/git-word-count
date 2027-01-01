import typer

from ..config import load_config, save_config, CONFIG_PATH, get_emails

config_app = typer.Typer(help="Manage gwc settings")
email_app = typer.Typer(help="Manage author emails")
config_app.add_typer(email_app, name="email")


def _save_emails(data: dict, emails: list[str]) -> None:
    data["emails"] = emails
    save_config(data)
    typer.echo(f"Emails: {', '.join(emails) or '(none, git user.email is used)'}")


@config_app.command("path")
def get_path():
    typer.echo(CONFIG_PATH)


@email_app.command("list")
def email_list():
    """Show emails used for counting"""
    from_config = bool(load_config().get("emails"))
    emails = get_emails()

    if not emails:
        typer.echo("No emails: set one in gwc config or git user.email")
        return

    if not from_config:
        typer.echo("Config is empty, taken from git user.email:")
    for email in emails:
        typer.echo(email)

@email_app.command("set")
def email_set(emails: list[str]):
    """Replace the whole list"""
    _save_emails(load_config(), list(dict.fromkeys(emails)))


@email_app.command("add")
def email_add(email: str):
    """Add one email to the list"""
    data = load_config()
    emails = data.get("emails", [])
    if email in emails:
        typer.echo(f"Error: {email} is already in the list", err=True)
        raise typer.Exit(code=1)
    _save_emails(data, [*emails, email])


@email_app.command("remove")
def email_remove(email: str):
    """Remove one email from the list"""
    data = load_config()
    emails = data.get("emails", [])
    if email not in emails:
        typer.echo(f"Error: {email} is not in the list", err=True)
        raise typer.Exit(code=1)
    _save_emails(data, [e for e in emails if e != email])