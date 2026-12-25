#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "CLOUD-MANIFEST.json"
DOCUMENT_PATH = ROOT / "CLOUD-MANIFEST.md"


def render(manifest):
    owner = manifest["owner"]
    control_plane = manifest["controlPlane"]
    fleet = manifest["fleet"]
    hosting = manifest["hosting"]
    lines = [
        "# INTE UNIVERSAL CLOUD — MANIFEST OF RECORD",
        "",
        f"**Date:** {manifest['recordDate']}",
        f"**Authority:** {owner['displayName']} · Independent Owner",
        f"**Powered by:** {owner['organization']}™",
        "",
        "> This document is generated from `CLOUD-MANIFEST.json`. Edit the JSON manifest;",
        "> CI rejects changes that make this generated view drift.",
        "",
        "## 1. Control Plane",
        "",
        f"- Repo: `{control_plane['repository']}`",
        "- Purpose: single source of truth for fleet configuration and launch status.",
        f"- Fleet mode: **{fleet['mode'].upper()}**",
    ]
    if fleet["mode"] == "paused":
        lines.append(f"- Maintenance message: {fleet['maintenanceMessage']}")
    lines += [
        "",
        "## 2. Platform Coverage",
        "",
        "| Platform | Status | Notes |",
        "|----------|--------|-------|",
    ]
    for platform in manifest["platforms"]:
        lines.append(
            f"| {platform['name']} | {platform['status'].upper()} | {platform['notes']} |"
        )
    lines += [
        "",
        "## 3. Repository Roles",
        "",
        "| Repository | Visibility | Role | Status |",
        "|------------|------------|------|--------|",
    ]
    for repository in manifest["repositories"]:
        lines.append(
            f"| `{repository['name']}` | {repository['visibility']} | "
            f"{repository['role']} | {repository['status'].upper()} |"
        )
    lines += [
        "",
        "## 4. Hosting and Edge",
        "",
        f"- Static delivery: {hosting['staticProvider']}.",
        f"- Edge provider: {hosting['edgeProvider']} (owner-approved; deployment is not enabled until its secret is configured).",
        "- The edge Worker reads this manifest from the control plane; it does not hold a second configuration copy.",
        "",
        "## 5. Service Status",
        "",
        "| Service | Reported state |",
        "|---------|----------------|",
    ]
    for service, status in manifest["servicePrototypes"].items():
        lines.append(f"| {service} | `{status}` |")
    lines += [
        "",
        "## 6. Operational and Legal Notice",
        "",
        manifest["legalNotice"],
        "",
        "Fleet pause/resume is available only through the owner-verified workflow in this repository.",
        "All changes to configuration are commits on the control-plane repository.",
        "",
        "**End of Manifest**",
        "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Render or check the manifest's Markdown view.")
    parser.add_argument("--check", action="store_true", help="fail if the Markdown view is stale")
    args = parser.parse_args()
    try:
        rendered = render(json.loads(MANIFEST_PATH.read_text(encoding="utf-8")))
    except (OSError, json.JSONDecodeError, KeyError, TypeError) as error:
        print(f"Cannot render manifest: {error}", file=sys.stderr)
        return 1

    if args.check:
        if not DOCUMENT_PATH.exists() or DOCUMENT_PATH.read_text(encoding="utf-8") != rendered:
            print("CLOUD-MANIFEST.md is stale; run scripts/render_cloud_manifest.py.", file=sys.stderr)
            return 1
        print("CLOUD-MANIFEST.md matches CLOUD-MANIFEST.json.")
        return 0

    DOCUMENT_PATH.write_text(rendered, encoding="utf-8")
    print(f"Rendered {DOCUMENT_PATH.relative_to(ROOT)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
