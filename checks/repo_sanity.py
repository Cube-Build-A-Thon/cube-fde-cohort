"""Shape check that runs locally and in CI. No network, no model calls, no keys.

It checks that the files every submission needs exist, that no `.env` or data file is
tracked by Git, and that `.env` is ignored. It does not grade your answers.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = [
    "README.md",
    "CLAUDE.md",
    ".gitignore",
    ".env.example",
    ".github/pull_request_template.md",
    "briefs/MB1.md",
    "mb1/README.md",
    "data/README.md",
    "data/manifest.json",
    "scripts/fetch_data.py",
    "docs/decisions.md",
    "docs/debt-log.md",
]
DATA_SUFFIXES = (".csv", ".parquet", ".xlsx", ".duckdb", ".db", ".sqlite", ".zip")
ALLOWED_DATA = {"data/manifest.json"}


def tracked_files():
    try:
        out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    return out.splitlines()


def main() -> int:
    problems = [f"missing: {p}" for p in REQUIRED if not (ROOT / p).exists()]

    gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8") if (ROOT / ".gitignore").is_file() else ""
    if ".env" not in gitignore.splitlines():
        problems.append(".env is not in .gitignore")

    tracked = tracked_files()
    if tracked is None:
        print("SKIP  not a Git repository, tracked-file checks skipped")
    else:
        for f in tracked:
            name = Path(f).name
            if (name == ".env" or name.startswith(".env.")) and name != ".env.example":
                problems.append(f"tracked env file: {f}")
            if f.lower().endswith(DATA_SUFFIXES) and f not in ALLOWED_DATA:
                problems.append(f"tracked data file: {f} (data never goes into Git)")

    for p in problems:
        print(f"FAIL  {p}")
    if problems:
        return 1
    print(f"PASS  {len(REQUIRED)} required paths present, no env or data files tracked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
