#!/usr/bin/env python3
"""Executable packaging and manifest integrity tests for CineForge Director."""

import json
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import package_tool  # noqa: E402


class TestPackaging(unittest.TestCase):
    def test_fixture_count_and_uniqueness(self) -> None:
        doc = json.loads((ROOT / "tests" / "fixtures" / "package-integrity-cases.json").read_text(encoding="utf-8"))
        cases = doc["cases"]
        self.assertGreaterEqual(len(cases), 30)
        ids = [c["id"] for c in cases]
        self.assertEqual(len(ids), len(set(ids)))

    def test_live_manifest_and_staging_pass(self) -> None:
        manifest = json.loads((ROOT / "release" / "package-manifest.json").read_text(encoding="utf-8"))
        errs, warns = package_tool.validate_manifest(ROOT, manifest)
        self.assertEqual(errs, [])
        self.assertTrue(any("LICENSE" in w for w in warns))
        stage_errs = package_tool.stage_test(ROOT, manifest)
        self.assertEqual(stage_errs, [])

    def test_path_traversal_and_prohibited_files_rejected(self) -> None:
        manifest = {
            "entrypoint": "SKILL.md",
            "files": [
                {"path": "../secret.txt", "sha256": "0" * 64},
                {"path": ".env", "sha256": "0" * 64},
                {"path": "SKILL.md", "sha256": "0" * 64},
                {"path": "SKILL.md", "sha256": "0" * 64},
            ],
        }
        errs, _ = package_tool.validate_manifest(ROOT, manifest)
        self.assertTrue(any("Unsafe" in e for e in errs))
        self.assertTrue(any("Duplicate" in e for e in errs))
        self.assertTrue(any("SHA-256 mismatch" in e for e in errs))

    def test_secret_pattern_detection_without_exposing_value(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            fp = pathlib.Path(tmp) / "sample.txt"
            fake_key = "AKIA" + "1234567890ABCDEF"
            fp.write_text(f"token={fake_key}\n", encoding="utf-8")
            hits = package_tool.check_secrets(fp)
            self.assertEqual(hits, ["aws_access_key"])
            self.assertNotIn(fake_key, ",".join(hits))


if __name__ == "__main__":
    unittest.main()

