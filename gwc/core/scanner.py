import os
from pathlib import Path


ALWAYS_IGNORE = {
    ".venv", "venv", "node_modules", "__pycache__", "$Recycle.Bin",
    ".cache", ".cargo", ".rustup", ".gradle", ".npm", ".nuget",
}
SYSTEM_IGNORE = {"Program Files"}

def find_repos(root: Path, explicit_path: bool = False) -> list[Path]:
    repos: list[Path] = []
    ignore_dirs = ALWAYS_IGNORE if explicit_path else (ALWAYS_IGNORE | SYSTEM_IGNORE)

    def _walk(current: Path) -> None:
        try:
            with os.scandir(current) as it:
                subdirs: list[Path] = []
                for entry in it:
                    if not entry.is_dir(follow_symlinks=False):
                        continue
                    if entry.name == ".git":
                        repos.append(current)
                        return
                    if entry.name not in ignore_dirs:
                        subdirs.append(Path(entry.path))
        except (PermissionError, OSError):
            return

        for d in subdirs:
            _walk(d)

    _walk(root.resolve())
    return repos
