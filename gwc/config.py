import subprocess
import tomllib
from pathlib import Path

import tomli_w
import typer

CONFIG_PATH = Path(typer.get_app_dir("gwc")) / "config.toml"


def get_git_email() -> str | None:
    try:
        res = subprocess.run(
            ["git", "config", "user.email"],
            capture_output=True,
            text=True,
            check=True,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    return res.stdout.strip() or None


def load_config() -> dict:
    if not CONFIG_PATH.exists():
        return {}
    with CONFIG_PATH.open("rb") as f:
        return tomllib.load(f)


def save_config(data: dict) -> None:
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with CONFIG_PATH.open("wb") as f:
        tomli_w.dump(data, f)


def get_emails() -> list[str]:
    emails = load_config().get("emails")
    if emails:
        return emails
    email = get_git_email()
    return [email] if email else []