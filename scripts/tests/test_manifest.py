import json
import sys
import unittest
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPT_DIR))

from render_launch_status import render_status
from validate_cloud_manifest import validate_manifest


ROOT = SCRIPT_DIR.parent
MANIFEST = json.loads((ROOT / "CLOUD-MANIFEST.json").read_text(encoding="utf-8"))


class CloudManifestTest(unittest.TestCase):
    def test_record_manifest_is_valid(self):
        self.assertEqual([], validate_manifest(MANIFEST))

    def test_control_plane_launch_status_matches_manifest(self):
        expected = render_status(MANIFEST, "INTE-UNIVERSAL-CLOUD-OF-RECORD")
        actual = (ROOT / "LAUNCH-STATUS.md").read_text(encoding="utf-8")
        self.assertEqual(expected, actual)

    def test_paused_fleet_requires_a_maintenance_message(self):
        manifest = json.loads(json.dumps(MANIFEST))
        manifest["fleet"]["mode"] = "paused"
        manifest["fleet"]["maintenanceMessage"] = " "

        self.assertIn(
            "paused fleet mode requires a maintenanceMessage",
            validate_manifest(manifest),
        )

    def test_cloudflare_requires_explicit_owner_approval(self):
        manifest = json.loads(json.dumps(MANIFEST))
        manifest["hosting"]["cloudflareBanLiftedByOwner"] = False

        self.assertIn(
            "Cloudflare deployment requires explicit owner approval in the manifest",
            validate_manifest(manifest),
        )

    def test_manifest_root_must_be_an_object(self):
        self.assertEqual(["manifest root must be a JSON object"], validate_manifest([]))

    def test_generated_launch_status_reflects_paused_mode(self):
        manifest = json.loads(json.dumps(MANIFEST))
        manifest["fleet"]["mode"] = "paused"

        status = render_status(manifest, "INTE-UNIVERSAL-HUB", "abc123")

        self.assertIn("**Fleet mode:** PAUSED", status)
        self.assertIn("**Maintenance:**", status)
        self.assertIn("`abc123`", status)

    def test_unknown_repository_cannot_receive_a_status_stamp(self):
        with self.assertRaises(ValueError):
            render_status(MANIFEST, "not-a-fleet-repository")


if __name__ == "__main__":
    unittest.main()
