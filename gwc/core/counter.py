from pathlib import Path
import subprocess
import shutil
from datetime import datetime

def count_repo(repo_path: Path, period: tuple[datetime, datetime | None], authors: list[str] | None = None) -> tuple[int, int]:
    git_exe = shutil.which("git")
    if not git_exe:
        return 0,0
    cmd = [
                git_exe,
                "log",
                "--all",
                f"--since={period[0]}",
                "--numstat",
                "--pretty=tformat:",
    ]
    if period[1]:
        cmd.append(f"--until={period[1]}")
    if authors:
        for author in authors:
            cmd.append(f"--author={author}")
    res = subprocess.run(
        cmd,
        cwd=repo_path,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip())
    added, deleted = 0, 0
    for line in res.stdout.splitlines():
        if not line:
            continue
        parts = line.split("\t")
        if parts[0].isdigit():
            added += int(parts[0])
            deleted += int(parts[1])
    return (added, deleted)
