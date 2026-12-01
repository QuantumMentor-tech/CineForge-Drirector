# QA Evidence and Result Standard

**Status:** Step 33 Deliverable  
**Last Updated:** 2026-12-01

---

## 1. Canonical Result Statuses
- **`PASS`:** Test was actually executed and met all acceptance criteria, backed by recorded evidence.
- **`FAIL`:** Executed check demonstrated that expected behavior was not met; record observed discrepancy, affected requirement, and impact.
- **`BLOCKED`:** Prerequisite, file, tool, permission, or evidence is unavailable. Not a pass and does not automatically imply defect.
- **`NOT RUN`:** Check was not executed (e.g., scheduled for Steps 34–37 or requires live LLM/Flow runtime). Never report `NOT RUN` as `PASS`.
- **`WARNING`:** Material limitation, uncertainty, or nonfatal condition that must stay visible; never overrides a `FAIL`.

## 2. Six Evidence Provenance Levels
1. `Direct test output` (command exit code, stdout/stderr, JSON/schema parse)
2. `Verified file or schema state` (inspected file path, line count, link check)
3. `Actual human evaluation` (rubric-backed human review)
4. `User-reported behavior` (supplied by user, not independently inspected)
5. `Model inference` (explicitly labeled hypothesis)
6. `Missing / unverified evidence`

## 3. Fifteen-Field Test-Case Contract
Compatible with `tests/fixtures/*.json` and future `tests/` suites:
1. `id` (unique stable ID) | 2. `title` / `scenario` | 3. `category` (`Static`, `Contract`, `Functional`, `Integration`, `Creative-Quality`, `Adversarial`, `Regression`) | 4. `requirement_refs` (`CFR-###`) | 5. `risk` (`Critical`/`High`/`Moderate`/`Low`) | 6. `preconditions` | 7. `input` | 8. `execution_method` | 9. `expected` | 10. `negative_conditions` | 11. `evidence_required` | 12. `result_status` | 13. `failure_details` | 14. `limitations` | 15. `revision_history`. *(Populate only applicable fields; never invent test-only claims.)*
