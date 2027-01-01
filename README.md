# git-word-count (gwc)

A CLI tool that counts added and deleted lines in your local Git repositories.
The name is a nod to the Unix `wc`: it is "`wc` for git".

## Requirements

- Python 3.11+
- Git available in `PATH`

## Installation

```bash
pipx install git-word-count
```

or with pip:

```bash
pip install git-word-count
```

## Usage

```bash
gwc stats                   # current repository, today
gwc stats week              # last 7 days
gwc stats 30d --all         # every repository under the current folder
gwc stats month-curr --all --path ~/projects
gwc stats 01.12.2026-31.12.2026
```

### Periods

| Format | Meaning |
|---|---|
| `today` (default) | since midnight |
| `week`, `month`, `year` | last 7, 30, 365 days |
| `Nd`, `Nw`, `Nm`, `Ny` | last N days, weeks, months (30 days), years (365 days) |
| `week-curr`, `month-curr`, `year-curr` | current calendar week, month, year |
| `DD.MM.YYYY-DD.MM.YYYY` | date range, both days included |

Relative periods include today.

### Options

| Option | Description |
|---|---|
| `--path PATH` | repository or folder to use (default: current folder) |
| `--all` | scan the folder for repositories |
| `--author EMAIL` | count only this author, can be repeated |
| `--all-authors` | count commits from everyone |
| `--explicit-path` | with `--all`, do not skip system folders |

## Author emails

By default gwc counts commits by the emails from its config.
If the config is empty, it uses `git config user.email`.

```bash
gwc config email list
gwc config email set me@example.com old@example.com
gwc config email add work@example.com
gwc config email remove old@example.com
gwc config path             # where the config file is stored
```

## How lines are counted

- Data comes from `git log --numstat` across all branches.
- Every text file counts, including lock files and data files. Binary files are skipped.
- Periods are matched against the commit date, so rebased or amended commits
  may show up as recent work.

## Development

```bash
git clone https://github.com/REvDl/git-word-count
cd git-word-count
pip install -e .
```

## License

GPL-3.0-or-later