# Release Candidate Process

Defines how **CineForge Director** assembles, identifies, verifies, and cleans up local release candidates without prematurely claiming official release status.

---

## 1. Candidate Lifecycle & Versioning
- **Baseline Version:** Derived from [SKILL.md](../SKILL.md) `metadata.version` (`0.1.0`), suffixed with `-rc1`, `-rc2`, etc. (`0.1.0-rc1`) until an official release is approved in later steps.
- **Lifecycle Stages:** `Source Repository` -> `Package Manifest (release/package-manifest.json)` -> `Generated Release Candidate (release/candidates/cineforge-director-<ver>.zip)` -> `Extracted Clean-Environment Verification` -> `Candidate Report` -> *(later)* `Official Release`.
- **Integrity vs. Authenticity:** SHA-256 checksums verify content integrity against the candidate metadata, not cryptographic publisher signing.

## 2. Build & Verification Commands
1. **Refresh Manifest & Build Candidate:**
   `python scripts/package_tool.py --build-manifest --validate --build-rc --verify-rc --rc-version 0.1.0-rc1`
2. **Run Packaging & Candidate Tests:**
   `python -m unittest discover -s tests/packaging -p "test_*.py" -v`

## 3. Clean-Environment Verification
`--verify-rc` extracts the ZIP into a disposable temporary directory, verifies zero path-traversal escapes, reconciles every extracted file and SHA-256 digest against `release/package-manifest.json`, and runs `scripts/validate_static_integrity.py` inside the extracted tree.

## 4. Rollback & Cleanup
Remove only `release/candidates/cineforge-director-0.1.0-rc1.zip` and `release/candidates/cineforge-director-0.1.0-rc1.json`. Source files in `SKILL.md`, `references/`, `templates/`, `schemas/`, `scripts/`, `docs/`, and `tests/` remain untouched.

