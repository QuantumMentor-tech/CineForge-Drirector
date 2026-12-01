#!/usr/bin/env python3
"""Executable release-candidate, clean-extraction, and reproducibility tests."""

import json
import pathlib
import sys
import tempfile
import unittest
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import package_tool  # noqa: E402


class TestReleaseCandidate(unittest.TestCase):
    def test_rc_fixture_count_and_uniqueness(self) -> None:
        doc = json.loads((ROOT / "tests" / "fixtures" / "release-candidate-cases.json").read_text(encoding="utf-8"))
        cases = doc["cases"]
        self.assertGreaterEqual(len(cases), 20)
        ids = [c["id"] for c in cases]
        self.assertEqual(len(ids), len(set(ids)))

    def test_reproducible_byte_identical_build_and_clean_verification(self) -> None:
        manifest = package_tool.build_manifest(ROOT)
        with tempfile.TemporaryDirectory(prefix="cineforge_repro_") as tmp:
            tdir = pathlib.Path(tmp)
            zip1 = tdir / "rc_a.zip"
            zip2 = tdir / "rc_b.zip"
            meta1 = package_tool.build_release_candidate(ROOT, manifest, zip1, "0.1.0-rc1")
            meta2 = package_tool.build_release_candidate(ROOT, manifest, zip2, "0.1.0-rc1")
            self.assertEqual(meta1["archive_sha256"], meta2["archive_sha256"])
            self.assertEqual(meta1["archive_bytes"], meta2["archive_bytes"])
            errs = package_tool.verify_release_candidate(zip1, manifest, meta1["archive_sha256"])
            self.assertEqual(errs, [])

    def test_hash_mismatch_and_unsafe_archive_entry_rejected(self) -> None:
        manifest = package_tool.build_manifest(ROOT)
        with tempfile.TemporaryDirectory(prefix="cineforge_bad_rc_") as tmp:
            tdir = pathlib.Path(tmp)
            bad_zip = tdir / "bad.zip"
            with zipfile.ZipFile(bad_zip, "w") as zf:
                zf.writestr("../escape.txt", "bad")
            errs = package_tool.verify_release_candidate(bad_zip, manifest, "0" * 64)
            self.assertTrue(any("SHA-256 mismatch" in e for e in errs))
            self.assertTrue(any("Unsafe archive entry" in e for e in errs))


if __name__ == "__main__":
    unittest.main()

