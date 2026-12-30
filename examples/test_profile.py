"""Run with python3 -B examples/test_profile.py from the pack checkout."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/laravel-quality-modern/scripts/profile.py"
LIVEWIRE = "livewire/livewire"


class ProfileTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.write("composer.json", {})

    def write(self, filename, data):
        path = self.root / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data), encoding="utf-8")

    def inspect(self):
        output = subprocess.check_output([sys.executable, "-B", str(SCRIPT), str(self.root)])
        return json.loads(output)

    def test_selected_release_including_modifier_boundary(self):
        for version, major, minor in [
            ("3.6.1", 3, 6), ("v4.0.9", 4, 0), ("4.1.0", 4, 1),
            ("v4.4.7", 4, 4), ("v5.0.0", 5, 0),
        ]:
            with self.subTest(version=version):
                packages = [{"name": LIVEWIRE, "version": version}]
                self.write("composer.lock", {"packages": packages})
                self.write("vendor/composer/installed.json", {"packages": packages})
                self.assertEqual(self.inspect()["livewire"], {
                    "source": "installed", "version": version, "major": major, "minor": minor,
                })

    def test_transitive_lock_only_and_boost_dev_dependency(self):
        self.write("composer.lock", {
            "packages": [{"name": LIVEWIRE, "version": "v4.4.7"}],
            "packages-dev": [{"name": "laravel/boost", "version": "v2.11.2"}],
        })
        result = self.inspect()
        self.assertEqual(result["livewire"]["source"], "lock")
        self.assertEqual(result["locked"]["laravel/boost"], "v2.11.2")

    def test_composer_one_custom_vendor_without_lock(self):
        self.write("composer.json", {"config": {"vendor-dir": "deps"}})
        self.write("deps/composer/installed.json", [{"name": LIVEWIRE, "version": "3.7.1"}])
        self.assertEqual(self.inspect()["livewire"]["major"], 3)

    def test_mismatch_and_omitted_package_select_no_version(self):
        self.write("composer.lock", {"packages": [{"name": LIVEWIRE, "version": "4.4.7"}]})
        for local in ("3.6.1", "4.4.6", None):
            with self.subTest(local=local):
                packages = [{"name": LIVEWIRE, "version": local}] if local else []
                self.write("vendor/composer/installed.json", {"packages": packages})
                result = self.inspect()
                self.assertEqual(result["livewire"]["source"], "mismatch")
                self.assertIsNone(result["livewire"]["major"])
                self.assertEqual(result["different_versions_in_both"], [LIVEWIRE] if local else [])

    def test_unknown_absent_and_constraint_are_distinct(self):
        self.assertEqual(self.inspect()["livewire"]["source"], "unknown")
        self.write("composer.lock", {"packages": [{"name": "laravel/framework", "version": "13.35.0"}]})
        self.assertEqual(self.inspect()["livewire"]["source"], "absent")
        self.write("composer.json", {"require": {LIVEWIRE: "^3 || ^4"}})
        evidence = self.inspect()["livewire"]
        self.assertEqual(evidence["source"], "constraint")
        self.assertIsNone(evidence["major"])

    def test_unstable_versions_require_manual_confirmation(self):
        for version in ("dev-main", "4.x-dev", "4.1.0-beta.1"):
            with self.subTest(version=version):
                self.write("composer.lock", {"packages": [{"name": LIVEWIRE, "version": version}]})
                evidence = self.inspect()["livewire"]
                self.assertEqual(evidence["version"], version)
                self.assertIsNone(evidence["minor"])
                self.assertIsNone(evidence["major"])

    def test_reject_external_metadata_link(self):
        with tempfile.TemporaryDirectory() as external:
            target = Path(external) / "composer.lock"
            target.write_text('{"packages":[]}', encoding="utf-8")
            (self.root / "composer.lock").symlink_to(target)
            result = subprocess.run([sys.executable, "-B", str(SCRIPT), str(self.root)], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, b"")


if __name__ == "__main__":
    unittest.main()
