#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "CLOUD-MANIFEST.json"
OWNER = "Quadrates256"


def render_status(manifest, repository_name, commit_sha=""):
    repository = next(
        (item for item in manifest["repositories"] if item["name"] == repository_name),
        None,
    )
    if repository is None:
        raise ValueError(f"{repository_name} is not registered in CLOUD-MANIFEST.json")

    status = repository["status"].upper()
    mode = manifest["fleet"]["mode"].upper()
    lines = [
        f"# LAUNCH STATUS — {repository_name}",
        "",
        f"**Repository status:** {status}",
        f"**Fleet mode:** {mode}",
        f"**Visibility:** {repository['visibility']}",
        f"**Role:** {repository['role']}",
        f"**Control plane:** https://github.com/{OWNER}/INTE-UNIVERSAL-CLOUD-OF-RECORD",
        f"**Canonical manifest:** https://github.com/{OWNER}/INTE-UNIVERSAL-CLOUD-OF-RECORD/blob/main/CLOUD-MANIFEST.json",
    ]
    if mode == "PAUSED":
        lines.append(f"**Maintenance:** {manifest['fleet']['maintenanceMessage']}")
    if commit_sha:
        lines.append(f"**Control-plane commit:** `{commit_sha}`")
    lines += [
        "",
        "This file is generated from the control-plane manifest. Edit configuration only in the control plane.",
        "",
        manifest["legalNotice"],
        "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Render one repository's generated launch status.")
    parser.add_argument("repository")
    parser.add_argument("--commit", default="")
    args = parser.parse_args()
    try:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        output = render_status(manifest, args.repository, args.commit)
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        print(f"Cannot render launch status: {error}", file=sys.stderr)
        return 1
    print(output, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
