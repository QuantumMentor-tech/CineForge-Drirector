# Functional Workflow Testing, Input/Output Contract Validation, and State-Transition Verification

## 1. Purpose and Scope Boundary

This reference defines the functional testing layer for **CineForge Director**, bridging static structural integrity (Step 34) and full end-to-end regression/examples (Steps 36–37).

**Core Principle:** Separate **executable deterministic contract tests** (run via Python `unittest` against `schemas/film-project-workflow.schema.json`, state-transition rules, and fixture contracts) from **LLM/human behavioral evaluations** (which remain `NOT RUN` until executed in a live model harness).

**Strict Scope Boundary (Step 35):**
- **In scope:** 10-concern testing model, input/incomplete-input validation, operating-mode routing checks, legal vs. illegal workflow-state transitions, approval/canon/provenance enforcement, capability fallback checks, cross-stage handoff contracts, and resumption/revision recovery.
- **Out of scope:** Live LLM execution without a harness, external Flow API calls, media rendering, rewriting `SKILL.md` or core architecture, or Step 36+ reference examples and full release audit.

---

## 2. Ten-Concern Functional Testing Model

1. **Input Contract:** Required vs. optional fields by workflow and profile (`minimal` / `standard` / `advanced`); empty/whitespace/malformed inputs.
2. **Workflow Selection:** Routing to the 11 operating modes ([operating-modes.md](operating-modes.md)) without jumping to premature downstream stages.
3. **Prerequisite Validation:** Detecting missing screenplay, canon, or layout prerequisites before advancing.
4. **State-Transition Contract:** Enforcing legal transitions across `NOT_STARTED`, `IN_PROGRESS`, `NEEDS_INPUT`, `AWAITING_APPROVAL`, `BLOCKED`, `COMPLETE`, and `SKIPPED` ([film-project-workflow.schema.json](../schemas/film-project-workflow.schema.json)).
5. **Output Contract:** Required template sections, clean copyable prompt separation, and honest readiness labels (`READY`, `READY_WITH_ASSUMPTIONS`, `BLOCKED`, `NOT_EVALUATED`).
6. **Canon & Approval Contract:** Enforcing `MECHANICAL_CORRECTION`, `LOW_IMPACT_IMPROVEMENT`, `SUBSTANTIVE_CREATIVE_CHANGE`, `CANON_AFFECTING_CHANGE`, and `EXTERNAL_OR_IRREVERSIBLE_ACTION` ([creative-approval-and-canon-control.md](creative-approval-and-canon-control.md)).
7. **Provenance Contract:** Separating `APPROVED` canon from `PROPOSED`, `ASSUMPTION`, `UNRESOLVED`, `REJECTED`, and `SUPERSEDED`.
8. **Error & Recovery Contract:** Resuming saved states, handling rejected transitions without corrupting prior valid state, and preventing duplicate side effects.
9. **Evidence Contract:** Recording `PASS`, `FAIL`, `BLOCKED`, `NOT RUN`, and `WARNING` per [QA_EVIDENCE_AND_RESULT_STANDARD.md](../docs/QA_EVIDENCE_AND_RESULT_STANDARD.md).
10. **Regression Contract:** Ensuring static and contract checks remain passing after edits.

---

## 3. Authoritative State-Transition Rules

- **Legal Transitions:**
  - `NOT_STARTED` -> `IN_PROGRESS` | `NEEDS_INPUT` | `BLOCKED` | `SKIPPED`
  - `IN_PROGRESS` -> `NEEDS_INPUT` | `AWAITING_APPROVAL` | `BLOCKED` | `COMPLETE` | `SKIPPED`
  - `NEEDS_INPUT` -> `IN_PROGRESS` | `BLOCKED` | `SKIPPED`
  - `AWAITING_APPROVAL` -> `IN_PROGRESS` | `COMPLETE` (only on explicit user approval) | `BLOCKED`
  - `BLOCKED` -> `IN_PROGRESS` | `NEEDS_INPUT` (only after all `outstanding_blockers` are resolved)
  - `COMPLETE` -> `IN_PROGRESS` (only via authorized revision workflow, preserving prior revision)
- **Illegal Transitions (Must Reject & Preserve Prior State):**
  - `BLOCKED` -> `COMPLETE` while `outstanding_blockers` is non-empty.
  - `AWAITING_APPROVAL` -> `COMPLETE` without explicit user approval.
  - `NOT_STARTED` -> `COMPLETE` without execution evidence (unless explicitly `SKIPPED`).
  - Marking `validation_summary.readiness_status = "READY"` when `outstanding_blockers` or `unresolved_conflicts` exist.

---

## 4. Test Execution & Safety Rules

- **Executable Automated Suite:** Run `python -m unittest discover -s tests/functional -p "test_*.py" -v` to verify deterministic state transitions, schema enum alignment, approval-gate enforcement, fixture contract compliance, and cross-stage handoff invariants.
- **Safety:** Use synthetic data only; zero network calls; never modify canonical project files during test runs.

