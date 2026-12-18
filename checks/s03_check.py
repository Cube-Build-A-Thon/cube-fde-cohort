"""Checks an S03 lab branch and its pull request description.

Run from the root of your repository (or give the path to it instead of the dot):
    python checks/s03_check.py . --pr <file with your pull request description>
        [--branch NAME] [--base dev|main]

--branch defaults to the branch you have checked out. --base defaults to dev if your repository has a dev
branch (the ladder: main, stage, dev), otherwise to main. Copy your pull request
description from GitHub into a text file for --pr. Nothing is changed and nothing goes over the
network. Standard library and git only.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

MAX_SUMMARY = 72          # Pro Git suggests about 50; 72 is where most tools cut the line
MAX_PR_LINES = 1000       # the workbook's common mistake; Google's guide: 1,000 is usually too large
NOTE_PR_LINES = 100       # Google's guide: 100 lines is usually a reasonable size
NOT_IMPERATIVE = {"adds", "fixes", "updates", "removes", "changes", "creates", "makes", "moves", "renames",
                  "uses", "deletes", "improves", "refactors", "implements", "cleans", "loads", "writes"}
# A summary made only of these words says nothing a reader can search for: "update stuff", "fix bug".
VAGUE_WORDS = {"update", "updates", "updated", "fix", "fixes", "fixed", "change", "changes", "changed", "wip",
               "stuff", "things", "misc", "minor", "edit", "edits", "tweak", "tweaks", "work", "commit", "save",
               "test", "tests", "bug", "bugs", "code", "files", "file", "some", "more", "it", "a", "the", "and",
               "small", "final", "new", "done", "again", "cleanup"}
SECRET_FILE = re.compile(r"(^|/)(\.env(\..+)?|id_rsa|id_ed25519|.+\.pem|.+\.key)$")
EXAMPLE_ENV = re.compile(r"(^|/)\.env\.example$")
DATA_FILE = re.compile(r"\.(csv|parquet|xlsx|xls|duckdb|db|sqlite|zip|json\.gz)$", re.I)
SECRET = re.compile(
    r"sk-ant-[A-Za-z0-9_-]{8,}|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}"
    r"|(?i:(api[_-]?key|secret|password|token)\s*[:=]\s*['\"]?[A-Za-z0-9_\-./+]{8,})")
PR_PARTS = ("What", "Why", "How tested", "Risk")
results = []


def report(name, ok, detail=""):
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}{': ' + detail if detail and not ok else ''}")


def git(repo, *args):
    out = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8")
    if out.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {out.stderr.strip()}")
    return out.stdout


def pr_sections(text):
    """Heading -> its text, with HTML comments (the template's hints) removed."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    parts = re.split(r"^#{1,6}\s*(.+?)\s*$", text, flags=re.M)
    return {parts[i].strip().lower(): parts[i + 1].strip() for i in range(1, len(parts) - 1, 2)}


def main(argv):
    ap = argparse.ArgumentParser(description="Checks an S03 lab branch.")
    ap.add_argument("repo")
    ap.add_argument("--pr", required=True, help="a text file holding your pull request description")
    ap.add_argument("--branch")
    ap.add_argument("--base", help="the branch your pull request goes into; default dev if it exists, else main")
    a = ap.parse_args(argv[1:])
    repo = Path(a.repo).resolve()

    def has_branch(name):
        return any(subprocess.run(["git", "-C", str(repo), "rev-parse", "--verify", "--quiet", ref],
                                  capture_output=True).returncode == 0
                   for ref in (f"refs/heads/{name}", f"refs/remotes/origin/{name}"))

    ladder = has_branch("dev")
    a.base = a.base or ("dev" if ladder else "main")
    try:
        branch = a.branch or git(repo, "rev-parse", "--abbrev-ref", "HEAD").strip()
        base = git(repo, "merge-base", a.base, branch).strip()
    except RuntimeError as e:
        print(f"Cannot read the repository: {e}", file=sys.stderr)
        return 2
    pr_file = Path(a.pr)
    if not pr_file.is_file():
        print(f"No such file: {pr_file}", file=sys.stderr)
        return 2
    print(f"Checking branch {branch} against {a.base}\n")

    report("the work is on its own branch, not the base", branch not in (a.base, "HEAD"), f"you are on {branch}")
    if ladder:
        missing = [n for n in ("main", "stage", "dev") if not has_branch(n)]
        report("the ladder exists: main, stage and dev", not missing, "missing " + ", ".join(missing))
        report("the branch is named feature/<change>", branch.startswith("feature/"),
               f"{branch} does not start with feature/; rename it with: git branch -m feature/<change>")

    # Commits
    commits = git(repo, "rev-list", "--reverse", f"{base}..{branch}").split()
    report("committed in more than one step", len(commits) >= 2, f"{len(commits)} commit(s) on the branch")
    for c in commits:
        summary = git(repo, "log", "-1", "--format=%s", c).strip()
        first = summary.split()[0].lower() if summary else ""
        problems = []
        if len(summary) > MAX_SUMMARY:
            problems.append(f"{len(summary)} characters, keep it under {MAX_SUMMARY}")
        words = [w.strip(".,!:;").lower() for w in summary.split()]
        if len(words) < 2 or all(w in VAGUE_WORDS for w in words):
            problems.append("too vague to find later; say what changed")
        elif first.endswith("ed") or first.endswith("ing") or first in NOT_IMPERATIVE:
            problems.append(f"'{summary.split()[0]}' is not the imperative; write it as an instruction, e.g. 'Add'")
        if summary.endswith("."):
            problems.append("no full stop at the end of the summary")
        report(f"commit {c[:7]} message: \"{summary[:50]}\"", not problems, "; ".join(problems))

    # Secrets and data, anywhere in the branch's history
    added = []
    for c in commits:
        for line in git(repo, "show", "--name-status", "--format=", c).splitlines():
            status, *paths = line.split("\t")
            if status[0] in "AMRC":
                added.append((c, paths[-1]))
    secret_files = sorted({f"{p} (in {c[:7]})" for c, p in added if SECRET_FILE.search(p) and not EXAMPLE_ENV.search(p)})
    report("no .env, key file or other secret file in any commit", not secret_files, ", ".join(secret_files))
    leaked = []
    for c in commits:
        for line in git(repo, "show", "--format=", "-U0", c).splitlines():
            if line.startswith("+") and not line.startswith("+++") and SECRET.search(line):
                leaked.append(c[:7])
                break
    report("no key, token or password in any added line", not leaked, f"in commit(s) {', '.join(leaked)}" if leaked else "")
    data = sorted({f"{p} (in {c[:7]})" for c, p in added if DATA_FILE.search(p)})
    report("no data files in any commit", not data, ", ".join(data))
    report("no whitespace errors (git diff --check)",
           subprocess.run(["git", "-C", str(repo), "diff", "--check", base, branch], capture_output=True).returncode == 0,
           "run: git diff --check " + a.base + " " + branch)

    # Size
    stat = git(repo, "diff", "--numstat", base, branch)
    size = sum(int(x) + int(y) for x, y, *_ in (line.split("\t") for line in stat.splitlines() if line)
               if x.isdigit() and y.isdigit())
    report(f"the pull request is under {MAX_PR_LINES} changed lines", size < MAX_PR_LINES, f"{size} lines")

    # The description
    sections = pr_sections(pr_file.read_text(encoding="utf-8"))
    for part in PR_PARTS:
        body = sections.get(part.lower(), "")
        report(f"the description has a filled-in '{part}' section", len(body.split()) >= 3,
               "missing" if part.lower() not in sections else "empty or under 3 words")

    print(f"\n{sum(results)} of {len(results)} checks passed.")
    if NOTE_PR_LINES <= size < MAX_PR_LINES:
        print(f"Note, not graded: {size} changed lines. Around {NOTE_PR_LINES} is usually easier to review.")
    print("Not checked here: your two review comments on a classmate's pull request. A person reads those.")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
