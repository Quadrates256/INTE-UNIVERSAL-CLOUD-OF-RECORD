#!/usr/bin/env python3
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_REPOSITORIES = {
    "INTE-UNIVERSAL-HUB",
    "aifma-spaceforce-institution",
    "Meta-Muse",
    "INTE-UNIVERSAL-CLOUD-OF-RECORD",
}
ALLOWED_STATUSES = {
    "active",
    "live",
    "ready",
    "registered",
    "designation-only",
}


def validate_manifest(manifest):
    errors = []
    if not isinstance(manifest, dict):
        return ["manifest root must be a JSON object"]
    if manifest.get("schemaVersion") != 1:
        errors.append("schemaVersion must be 1")
    if not isinstance(manifest.get("recordDate"), str):
        errors.append("recordDate must be a string")

    owner = manifest.get("owner")
    if not isinstance(owner, dict) or owner.get("githubLogin") != "Quadrates256":
        errors.append("owner.githubLogin must remain Quadrates256")
    control_plane = manifest.get("controlPlane")
    if not isinstance(control_plane, dict) or control_plane.get("repository") != "INTE-UNIVERSAL-CLOUD-OF-RECORD":
        errors.append("controlPlane.repository must name the control-plane repository")

    fleet = manifest.get("fleet")
    if not isinstance(fleet, dict):
        fleet = {}
        errors.append("fleet must be a JSON object")
    if fleet.get("mode") not in {"active", "paused"}:
        errors.append("fleet.mode must be active or paused")
    if fleet.get("ownerOnlyKillSwitch") is not True:
        errors.append("fleet.ownerOnlyKillSwitch must be true")
    if fleet.get("mode") == "paused" and not str(fleet.get("maintenanceMessage", "")).strip():
        errors.append("paused fleet mode requires a maintenanceMessage")

    repositories = manifest.get("repositories", [])
    if not isinstance(repositories, list):
        repositories = []
        errors.append("repositories must be a JSON array")
    if any(not isinstance(repository, dict) for repository in repositories):
        errors.append("each repository entry must be a JSON object")
        repositories = [repository for repository in repositories if isinstance(repository, dict)]
    names = [repository.get("name") for repository in repositories]
    if any(not isinstance(name, str) for name in names):
        errors.append("each repository name must be a string")
    valid_names = [name for name in names if isinstance(name, str)]
    if set(valid_names) != EXPECTED_REPOSITORIES or len(names) != len(EXPECTED_REPOSITORIES):
        errors.append("repositories must list each of the four fleet repositories exactly once")
    for repository in repositories:
        if not repository.get("role") or not repository.get("launchFile"):
            errors.append(f"{repository.get('name')}: role and launchFile are required")
        if repository.get("visibility") not in {"public", "private"}:
            errors.append(f"{repository.get('name')}: visibility must be public or private")
        if repository.get("status") not in ALLOWED_STATUSES:
            errors.append(f"{repository.get('name')}: status is not recognized")

    platforms = manifest.get("platforms")
    if not isinstance(platforms, list) or not platforms:
        errors.append("platforms must be a non-empty JSON array")
    elif any(
        not isinstance(platform, dict)
        or platform.get("status") not in ALLOWED_STATUSES
        or not platform.get("name")
        for platform in platforms
    ):
        errors.append("each platform requires a name and a recognized status")

    hosting = manifest.get("hosting")
    if not isinstance(hosting, dict) or hosting.get("edgeProvider") != "Cloudflare Workers":
        errors.append("hosting.edgeProvider must match the owner-approved edge provider")
    if not isinstance(hosting, dict) or hosting.get("cloudflareBanLiftedByOwner") is not True:
        errors.append("Cloudflare deployment requires explicit owner approval in the manifest")
    legal_notice = manifest.get("legalNotice")
    if not isinstance(legal_notice, str) or "prototype" not in legal_notice.lower():
        errors.append("legalNotice must preserve prototype-only language")
    if not isinstance(legal_notice, str) or "licensed" not in legal_notice.lower():
        errors.append("legalNotice must preserve the licensed-provider requirement")
    return errors


def main():
    manifest_path = ROOT / "CLOUD-MANIFEST.json"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"Invalid CLOUD-MANIFEST.json: {error}", file=sys.stderr)
        return 1

    errors = validate_manifest(manifest)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print("CLOUD-MANIFEST.json is valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
