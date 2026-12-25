#!/usr/bin/env python3
import json
import os
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ALLOWED_REPOSITORIES = {
    repository["name"]
    for repository in json.loads(
        (ROOT / "CLOUD-MANIFEST.json").read_text(encoding="utf-8")
    )["repositories"]
    if repository["name"] != "INTE-UNIVERSAL-CLOUD-OF-RECORD"
}


def main():
    if len(sys.argv) != 3:
        print("usage: report_repo_status.py REPOSITORY COMMIT_SHA", file=sys.stderr)
        return 2
    repository, commit_sha = sys.argv[1:]
    if repository not in ALLOWED_REPOSITORIES:
        print(f"Unregistered repository report: {repository}", file=sys.stderr)
        return 1
    if not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", commit_sha):
        print("Commit SHA must be a full 40- or 64-character hexadecimal value.", file=sys.stderr)
        return 1

    summary = Path(os.environ["GITHUB_STEP_SUMMARY"])
    summary.write_text(
        "## Fleet repository report\n\n"
        f"- Repository: `{repository}`\n"
        f"- Reported main-branch commit: [`{commit_sha}`]"
        f"(https://github.com/Quadrates256/{repository}/commit/{commit_sha})\n"
        "- This is an observation only; configuration remains in `CLOUD-MANIFEST.json`.\n",
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
