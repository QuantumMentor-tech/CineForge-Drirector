#!/usr/bin/env python3
"""Deterministic packaging manifest builder, validator, and safe staging tester for CineForge Director."""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

INCLUDED_ROOT_FILES = ["SKILL.md", "README.md"]
INCLUDED_GLOBS = [
    ("references", "*.md", "runtime_reference"),
    ("templates", "**/*.md", "production_template"),
    ("schemas", "*.json", "schema_contract"),
    ("scripts", "*.py", "validation_tooling"),
    ("docs", "*.md", "documentation"),
    ("tests", "**/*.json", "test_fixture"),
    ("tests", "**/*.py", "test_suite"),
]
EXCLUDED_PATTERNS = [
    ".git/",
    "__pycache__/",
    "*.pyc",
    ".DS_Store",
    "Thumbs.db",
    ".env",
    "*.key",
    "*.pem",
    "release/",
    "Done 37 to 42 steps/",
    "*.zip",
    "*.tar.gz",
]
SECRET_PATTERNS = [
    ("aws_access_key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("private_key_block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
]


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def is_safe_relpath(rel_str: str) -> bool:
    if not rel_str or rel_str.startswith("/") or "\\" in rel_str or ":" in rel_str:
        return False
    parts = pathlib.PurePosixPath(rel_str).parts
    return ".." not in parts and "." not in parts


def check_secrets(path: pathlib.Path) -> list[str]:
    findings: list[str] = []
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return findings
    for rule_name, rx in SECRET_PATTERNS:
        if rx.search(text):
            findings.append(rule_name)
    return findings


def collect_package_entries(root: pathlib.Path) -> list[dict]:
    entries: list[dict] = []
    seen: set[str] = set()
    root_resolved = root.resolve()

    def add_file(p: pathlib.Path, role: str, required: bool) -> None:
        if p.is_symlink():
            target = p.resolve()
            if not str(target).startswith(str(root_resolved)):
                raise ValueError(f"Symlink escape rejected: {p}")
        rel = p.relative_to(root).as_posix()
        if rel in seen:
            return
        if not is_safe_relpath(rel):
            raise ValueError(f"Unsafe relative path: {rel}")
        seen.add(rel)
        entries.append(
            {
                "path": rel,
                "role": role,
                "required": required,
                "sha256": sha256_file(p),
                "bytes": p.stat().st_size,
            }
        )

    for fname in INCLUDED_ROOT_FILES:
        fp = root / fname
        if fp.is_file():
            add_file(fp, "entrypoint" if fname == "SKILL.md" else "overview", True)

    for folder, pattern, role in INCLUDED_GLOBS:
        base = root / folder
        if not base.is_dir():
            continue
        for fp in sorted(base.glob(pattern)):
            if fp.is_file() and "__pycache__" not in fp.parts:
                add_file(fp, role, role in {"runtime_reference", "schema_contract"})

    entries.sort(key=lambda e: e["path"])
    return entries


def build_manifest(root: pathlib.Path) -> dict:
    entries = collect_package_entries(root)
    return {
        "manifest_version": "1.0.0",
        "project_id": "cineforge-director",
        "display_name": "CineForge Director",
        "package_stage": "manifest-and-staging-verified (not final release archive)",
        "entrypoint": "SKILL.md",
        "external_runtime_dependencies": [
            "Agent Skills-compatible AI host/runtime",
            "LLM inference provider (for live conversational execution)",
            "Google Flow web interface (for manual video generation; live UI traits NEEDS_VERIFICATION)",
        ],
        "exclusion_policy": EXCLUDED_PATTERNS,
        "licensing_notice": "No LICENSE file is currently present in repository; maintainer review required before external distribution.",
        "file_count": len(entries),
        "total_bytes": sum(e["bytes"] for e in entries),
        "files": entries,
    }


def validate_manifest(root: pathlib.Path, manifest: dict) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    if manifest.get("entrypoint") != "SKILL.md":
        errors.append("Manifest entrypoint must be 'SKILL.md'")
    files = manifest.get("files")
    if not isinstance(files, list) or not files:
        return ["Manifest 'files' list is missing or empty"], warnings

    seen: set[str] = set()
    root_resolved = root.resolve()
    for item in files:
        rel = item.get("path", "")
        if not is_safe_relpath(rel):
            errors.append(f"Unsafe or invalid path in manifest: {rel!r}")
            continue
        if rel in seen:
            errors.append(f"Duplicate path in manifest: {rel}")
            continue
        seen.add(rel)

        for pat in EXCLUDED_PATTERNS:
            clean = pat.rstrip("/")
            if pat.endswith("/") and (rel.startswith(clean + "/") or rel == clean):
                errors.append(f"Excluded directory included in manifest: {rel}")
            elif pat.startswith("*.") and rel.endswith(pat[1:]):
                errors.append(f"Excluded extension included in manifest: {rel}")

        fp = (root / rel).resolve()
        if not str(fp).startswith(str(root_resolved)):
            errors.append(f"Path escapes repository root: {rel}")
            continue
        if not fp.is_file():
            errors.append(f"Missing packaged file on disk: {rel}")
            continue
        actual_hash = sha256_file(fp)
        if item.get("sha256") != actual_hash:
            errors.append(f"SHA-256 mismatch for {rel}")
        secret_hits = check_secrets(fp)
        if secret_hits:
            errors.append(f"Secret pattern detected in {rel}: {', '.join(secret_hits)}")

    if "SKILL.md" not in seen:
        errors.append("Required entrypoint 'SKILL.md' missing from manifest")
    if not (root / "LICENSE").exists():
        warnings.append("No LICENSE file present in repository")

    return errors, warnings


def stage_test(root: pathlib.Path, manifest: dict) -> list[str]:
    errors: list[str] = []
    with tempfile.TemporaryDirectory(prefix="cineforge_stage_") as tmp:
        stage_root = pathlib.Path(tmp).resolve()
        for item in manifest.get("files", []):
            rel = item["path"]
            if not is_safe_relpath(rel):
                errors.append(f"Rejected unsafe staging path: {rel}")
                continue
            dest = (stage_root / rel).resolve()
            if not str(dest).startswith(str(stage_root)):
                errors.append(f"Staging path escape detected: {rel}")
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(root / rel, dest)
            if sha256_file(dest) != item["sha256"]:
                errors.append(f"Staged SHA-256 mismatch: {rel}")
        if not (stage_root / "SKILL.md").is_file():
            errors.append("Staged SKILL.md missing")
    return errors


def build_release_candidate(
    root: pathlib.Path, manifest: dict, out_zip: pathlib.Path, rc_version: str = "0.1.0-rc1"
) -> dict:
    """Assemble a deterministic ZIP release candidate from the validated manifest."""
    errs, _ = validate_manifest(root, manifest)
    if errs:
        raise ValueError("Pre-build manifest validation failed: " + "; ".join(errs))

    out_zip.parent.mkdir(parents=True, exist_ok=True)
    fixed_dt = (2026, 12, 1, 0, 0, 0)
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for item in sorted(manifest["files"], key=lambda x: x["path"]):
            rel = item["path"]
            data = (root / rel).read_bytes()
            zi = zipfile.ZipInfo(filename=rel, date_time=fixed_dt)
            zi.external_attr = 0o644 << 16
            zf.writestr(zi, data)

    archive_sha = sha256_file(out_zip)
    meta = {
        "project_id": manifest["project_id"],
        "candidate_id": rc_version,
        "skill_metadata_version": "0.1.0",
        "candidate_status": "RELEASE_CANDIDATE_ASSEMBLED (not official release)",
        "package_format": "zip",
        "archive_path": out_zip.relative_to(root).as_posix() if out_zip.is_relative_to(root) else str(out_zip),
        "archive_bytes": out_zip.stat().st_size,
        "archive_sha256": archive_sha,
        "manifest_file_count": manifest["file_count"],
        "source_snapshot": "working-tree (git not initialized)",
        "reproducibility_note": "Deterministic entry ordering and fixed ZIP timestamp (2026-12-01 00:00:00).",
        "limitations": [
            "No LICENSE file present in repository",
            "Live AI host import and live Google Flow UI checks NOT RUN",
        ],
    }
    return meta


def verify_release_candidate(archive_path: pathlib.Path, manifest: dict, expected_sha256: str | None = None) -> list[str]:
    """Verify archive readability, checksum, clean extraction, inventory match, and extracted static integrity."""
    errors: list[str] = []
    if not archive_path.is_file():
        return [f"Archive not found: {archive_path}"]
    actual_sha = sha256_file(archive_path)
    if expected_sha256 and actual_sha != expected_sha256:
        errors.append(f"Archive SHA-256 mismatch: expected {expected_sha256}, got {actual_sha}")

    manifest_map = {item["path"]: item["sha256"] for item in manifest.get("files", [])}
    with tempfile.TemporaryDirectory(prefix="cineforge_rc_extract_") as tmp:
        extract_root = pathlib.Path(tmp).resolve()
        try:
            with zipfile.ZipFile(archive_path, "r") as zf:
                names = zf.namelist()
                if len(names) != len(set(names)):
                    errors.append("Duplicate entries inside archive")
                for zi in zf.infolist():
                    if not is_safe_relpath(zi.filename):
                        errors.append(f"Unsafe archive entry path: {zi.filename}")
                        continue
                    dest = (extract_root / zi.filename).resolve()
                    if not str(dest).startswith(str(extract_root)):
                        errors.append(f"Archive extraction escape: {zi.filename}")
                        continue
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(zf.read(zi.filename))
        except Exception as exc:
            errors.append(f"Archive read/extract failure: {exc}")
            return errors

        extracted_files = {
            p.relative_to(extract_root).as_posix(): sha256_file(p)
            for p in extract_root.rglob("*")
            if p.is_file()
        }
        if set(extracted_files.keys()) != set(manifest_map.keys()):
            missing = sorted(set(manifest_map.keys()) - set(extracted_files.keys()))
            extra = sorted(set(extracted_files.keys()) - set(manifest_map.keys()))
            if missing:
                errors.append(f"Extracted archive missing manifest files: {missing[:5]}")
            if extra:
                errors.append(f"Extracted archive has undeclared files: {extra[:5]}")
        for rel, expected_h in manifest_map.items():
            if rel in extracted_files and extracted_files[rel] != expected_h:
                errors.append(f"Extracted file SHA-256 mismatch: {rel}")

        validator_script = extract_root / "scripts" / "validate_static_integrity.py"
        if validator_script.is_file() and not errors:
            proc = subprocess.run(
                [sys.executable, str(validator_script)],
                cwd=str(extract_root),
                capture_output=True,
                text=True,
            )
            if proc.returncode != 0:
                errors.append(f"Extracted static validator failed (exit {proc.returncode})")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="CineForge Director packaging tool")
    parser.add_argument("--build-manifest", action="store_true")
    parser.add_argument("--validate", action="store_true")
    parser.add_argument("--stage-test", action="store_true")
    parser.add_argument("--build-rc", action="store_true")
    parser.add_argument("--verify-rc", action="store_true")
    parser.add_argument("--rc-version", default="0.1.0-rc1")
    args = parser.parse_args()

    root = pathlib.Path(__file__).resolve().parent.parent
    manifest_path = root / "release" / "package-manifest.json"
    rc_dir = root / "release" / "candidates"
    rc_zip = rc_dir / f"cineforge-director-{args.rc_version}.zip"
    rc_meta_path = rc_dir / f"cineforge-director-{args.rc_version}.json"

    if args.build_manifest:
        manifest = build_manifest(root)
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print(f"MANIFEST_BUILT: {manifest_path.relative_to(root)} ({manifest['file_count']} files, {manifest['total_bytes']} bytes)")

    if args.validate or args.stage_test:
        if not manifest_path.is_file():
            print("FAIL: release/package-manifest.json not found")
            return 1
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        errs, warns = validate_manifest(root, manifest)
        for w in warns:
            print(f"WARN: {w}")
        if args.stage_test and not errs:
            errs.extend(stage_test(root, manifest))
            if not errs:
                print("STAGE_TEST: PASS (disposable temp staging verified and cleaned)")
        for e in errs:
            print(f"FAIL: {e}")
        print(f"PACKAGE_VALIDATION_FAILURES: {len(errs)}")
        if errs:
            return 1

    if args.build_rc:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        meta = build_release_candidate(root, manifest, rc_zip, args.rc_version)
        rc_meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
        print(f"RC_BUILT: {meta['archive_path']} ({meta['archive_bytes']} bytes, sha256={meta['archive_sha256']})")

    if args.verify_rc:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        expected_sha = None
        if rc_meta_path.is_file():
            expected_sha = json.loads(rc_meta_path.read_text(encoding="utf-8")).get("archive_sha256")
        rc_errs = verify_release_candidate(rc_zip, manifest, expected_sha)
        for e in rc_errs:
            print(f"RC_FAIL: {e}")
        print(f"RC_VERIFICATION_FAILURES: {len(rc_errs)}")
        return 1 if rc_errs else 0

    return 0


if __name__ == "__main__":
    sys.exit(main())

