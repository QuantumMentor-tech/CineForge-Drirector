# Developer and Maintainer Guide

Instructions for safely maintaining and extending **CineForge Director**.

---

## 1. Repository Orientation
See [FILE_ROLE_MATRIX.md](FILE_ROLE_MATRIX.md) and [ARCHITECTURE_DECISIONS.md](ARCHITECTURE_DECISIONS.md) for Layer A (reusable skill files) vs. Layer B (per-film user project files). Never leak film-specific story facts into Layer A instructions.

## 2. Safe Maintenance Sequence
1. Inspect [ROADMAP.md](ROADMAP.md) and [ARCHITECTURE_DECISIONS.md](ARCHITECTURE_DECISIONS.md).
2. Identify the authoritative owner ([CANON_AND_SOURCE_OF_TRUTH.md](CANON_AND_SOURCE_OF_TRUTH.md)).
3. Inspect dependent `references/`, `templates/`, `schemas/`, and `tests/fixtures/`.
4. Check repository/Git state and preserve all pre-existing user modifications.
5. Make the smallest authorized change without duplicating authoritative rules.
6. Update cross-references and [DOCUMENTATION_COVERAGE_MATRIX.md](DOCUMENTATION_COVERAGE_MATRIX.md) / [TEST_COVERAGE_MATRIX.md](TEST_COVERAGE_MATRIX.md) as needed.
7. Run all validation commands in [TESTING_GUIDE.md](TESTING_GUIDE.md).
8. Review the diff and report executed checks plus unexecuted limitations honestly.

## 3. Extending Workflows Safely
When adding a new workflow or specialist reference:
- Update routing in [SKILL.md](../SKILL.md) (keep `SKILL.md` under 500 lines) and [INDEX.md](INDEX.md).
- Align any new template fields with `schemas/film-project-workflow.schema.json`.
- Add synthetic fixtures in `tests/fixtures/` and executable contract tests in `tests/`.
- Never weaken assertions or delete failing tests to silence regressions.

