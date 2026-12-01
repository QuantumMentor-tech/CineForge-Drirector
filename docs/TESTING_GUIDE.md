# Testing and Validation Guide

Reproducible commands for validating **CineForge Director** using Python 3 standard library (no external packages or network access required).

---

## 1. Verified Validation Commands

| Suite | Command | What It Validates |
| :--- | :--- | :--- |
| **Static Integrity (Layers A–G)** | `python scripts/validate_static_integrity.py` | Required files, `SKILL.md` frontmatter & line count (`< 500`), schema JSON parsing, local Markdown links, fixture JSON & ID uniqueness, `CFR-001`–`CFR-014` traceability |
| **Functional Contracts** | `python -m unittest discover -s tests/functional -p "test_*.py" -v` | Schema `stage_enum`/`status_enum`, legal/illegal state transitions, readiness invariants, fixture traceability, key output templates |
| **Pipeline Integration** | `python -m unittest discover -s tests/integration -p "test_*.py" -v` | Cross-stage ID resolution (*The Last Signal* synthetic project), stale revision detection, approval-gated revision propagation, change isolation |
| **Adversarial & Robustness** | `python -m unittest discover -s tests/adversarial -p "test_*.py" -v` | Untrusted embedded-instruction isolation, distinct entity IDs, status rejection, QA exit-readiness logic |

## 2. Interpreting Results
Follow [QA_EVIDENCE_AND_RESULT_STANDARD.md](QA_EVIDENCE_AND_RESULT_STANDARD.md): `PASS` | `FAIL` | `BLOCKED` | `NOT RUN` | `WARNING`.

## 3. Known Test Limitations
- **Static & `unittest` suites** verify structural contracts, schemas, links, and deterministic state/reference rules.
- **Live LLM behavioral routing**, **creative-quality prose**, and **live Google Flow UI/media rendering** remain `NOT RUN` in this offline repository.
- External URLs (`EXTERNAL_URLS_NOT_RUN_OFFLINE`) are skipped in offline static validation.

