"""Smoke check that runs in CI: the repo has the files every submission needs.

It checks shape only. It makes no model calls and reads no keys.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = [
    "README.md",
    "CLAUDE.md",
    ".gitignore",
    ".env.example",
    ".github/pull_request_template.md",
    "docs/debt-log.md",
]


def main() -> int:
    missing = [p for p in REQUIRED if not (ROOT / p).is_file()]
    if (ROOT / ".env").exists() and ".env" not in (ROOT / ".gitignore").read_text():
        missing.append(".env is present but not in .gitignore")
    for p in missing:
        print(f"FAIL  {p}")
    if missing:
        return 1
    print(f"PASS  {len(REQUIRED)} required files present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
