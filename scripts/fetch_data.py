"""Download the MB1 dataset listed in data/manifest.json and check each file's SHA-256.

    python scripts/fetch_data.py            # download what is missing
    python scripts/fetch_data.py --force    # download everything again

Standard library only. base_url may be an https:// address or a file:// address.
"""
import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="download every file again")
    args = ap.parse_args()

    manifest = json.loads((DATA / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("base_url") in (None, "", "TBD") or not manifest.get("files"):
        print("The course team has not published the dataset yet (data/manifest.json is empty).")
        print("Nothing was downloaded. Ask in the cohort channel.")
        return 1

    failed = 0
    for entry in manifest["files"]:
        name, want = entry["name"], entry["sha256"]
        dest = DATA / name
        if dest.exists() and not args.force and sha256(dest) == want:
            print(f"ok       {name} (already here)")
            continue
        url = manifest["base_url"].rstrip("/") + "/" + name
        try:
            with urllib.request.urlopen(url) as resp:
                dest.write_bytes(resp.read())
        except Exception as exc:  # network and file errors both end up here
            print(f"FAIL     {name}: could not download ({exc})")
            failed += 1
            continue
        if sha256(dest) != want:
            dest.unlink()
            print(f"FAIL     {name}: checksum does not match, file removed")
            failed += 1
        else:
            print(f"ok       {name}")
    print(f"Dataset version {manifest.get('version')}: {len(manifest['files']) - failed} of {len(manifest['files'])} files ready")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
