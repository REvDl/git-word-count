from pathlib import Path
import subprocess
import shutil



def count_repo(repo_path: Path) -> tuple[int, int]:
    git_exe = shutil.which("git")
    if not git_exe:
        return 0,0

    res = subprocess.run(
        [
            git_exe,
            "log",
            "--all",
            "--since=midnight",
            "--numstat",
            "--pretty=tformat:",
        ],
        cwd=repo_path,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    added, deleted = 0, 0
    for line in res.stdout.splitlines():
        if not line:
            continue
        parts = line.split("\t")
        if parts[0].isdigit():
            added += int(parts[0])
            deleted += int(parts[1])
    return (added, deleted)
