#!/usr/bin/env python3
import argparse
import json
from pathlib import Path


MANIFEST_PATH = Path(__file__).resolve().parents[1] / "CLOUD-MANIFEST.json"


def main():
    parser = argparse.ArgumentParser(description="Change the owner-controlled fleet mode.")
    parser.add_argument("mode", choices=("active", "paused"))
    parser.add_argument("--message", default="")
    args = parser.parse_args()

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    manifest["fleet"]["mode"] = args.mode
    if args.mode == "paused" and args.message.strip():
        manifest["fleet"]["maintenanceMessage"] = args.message.strip()
    MANIFEST_PATH.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
