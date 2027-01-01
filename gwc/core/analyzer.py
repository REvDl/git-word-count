from datetime import datetime
from pathlib import Path
from .counter import count_repo as _count_repo
from .scanner import find_repos as _find_repos
from collections import defaultdict


def count_repo(
        path: Path,
        period: tuple[datetime, datetime | None],
        authors: list[str] | None = None) -> tuple[int, int]:
    return _count_repo(path, period, authors)


def find_repos(root: Path = Path("."), explicit_path: bool = False) -> list[Path]:
    return _find_repos(root, explicit_path)


def count_all(
    period: tuple[datetime, datetime | None],
    root: Path = Path("."), explicit_path: bool = False,
    authors: list[str] | None = None
) -> tuple[dict[Path, list[tuple[int, int]]], int, int]:
    total_added, total_deleted = 0, 0
    total_count_repos: defaultdict[Path, list[tuple[int, int]]] = defaultdict(list)

    for repo in _find_repos(root, explicit_path):
        try:
            added, deleted = _count_repo(repo, period, authors)
        except RuntimeError as e:
            print(f"Warning: skipped {repo}: {e}")
            continue
        if added != 0 or deleted != 0:
            total_count_repos[repo].append((added, deleted))
        total_added += added
        total_deleted += deleted

    return dict(total_count_repos), total_added, total_deleted
