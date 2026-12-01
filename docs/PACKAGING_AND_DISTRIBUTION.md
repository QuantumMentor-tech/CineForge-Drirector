# Packaging and Distribution Guide

Defines the offline-ready packaging architecture, manifest format, inclusion/exclusion rules, and integrity validation for **CineForge Director**.

---

## 1. Purpose & Stage Boundary
- **Authoritative Manifest:** `release/package-manifest.json` (generated deterministically from repository files by `scripts/package_tool.py`).
- **Stage Boundary:** Step 39 establishes the manifest, packaging utility, and disposable staging verification (`--stage-test`). Final release archive creation and publication belong to later release steps.

## 2. Prerequisites
- Python 3 (standard library only; zero external packages or network access required).

## 3. Inclusion & Exclusion Policy
- **Included:** `SKILL.md` (required entry point), `README.md`, `references/*.md`, `templates/**/*.md`, `schemas/*.json`, `scripts/*.py`, `docs/*.md`, `tests/**/*.json`, and `tests/**/*.py`.
- **Excluded:** `.git/`, `__pycache__/`, `*.pyc`, `.DS_Store`, `Thumbs.db`, `.env`, `*.key`, `*.pem`, `release/`, `Done 37 to 42 steps/`, `*.zip`, `*.tar.gz`.
- **Path & Secret Safety:** Rejects absolute paths, `..` traversal, symlinks escaping the repository root, and files matching secret patterns (reporting rule name & path only, never secret values).

## 4. Commands
- **Build & Validate Manifest + Staging Test:** `python scripts/package_tool.py --build-manifest --validate --stage-test`
- **Run Packaging Tests:** `python -m unittest discover -s tests/packaging -p "test_*.py" -v`

## 5. Offline Capabilities vs. External Dependencies
- **Available Offline:** All Markdown workflows, templates, JSON schemas, synthetic test fixtures, and Python validation scripts.
- **Requires External Environment:** An Agent Skills-compatible AI host, an LLM inference provider for live conversational execution, and Google Flow web UI for video generation (`NEEDS_VERIFICATION`).

## 6. Troubleshooting
- **Missing File / SHA-256 Mismatch:** Re-run `python scripts/package_tool.py --build-manifest --validate` after authorized file edits.
- **No `LICENSE` Warning:** Expected until maintainers add a repository `LICENSE` file prior to public distribution.

