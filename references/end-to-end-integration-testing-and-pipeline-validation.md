# End-to-End Integration Testing, Cross-Stage Handoff Validation, and Production Pipeline Consistency

## 1. Purpose and Scope Boundary

This reference defines the cross-stage integration-testing layer for **CineForge Director**, verifying that connected workflows, schemas, templates, and synthetic project records behave as one coherent production pipeline.

**Core Principle:** Integration tests verify **relationships, handoffs, source-of-truth boundaries, and revision propagation** across two or more connected stages—distinct from Step 34 static checks and Step 35 single-stage functional checks.

**Strict Scope Boundary (Step 36):**
- **In scope:** Cross-stage data flow (`Brief -> Screenplay -> Scene Breakdown -> Shot Plan -> Flow Prompt Package -> Sequence Map/Handoffs -> Run/Candidate -> Review/Editorial -> Audio/Color/Post-Prod`), canonical synthetic test project (*The Last Signal*), source-of-truth protection, revision propagation, change isolation, and read-only executable Python integration tests.
- **Out of scope:** Live LLM execution without a harness, external Flow API calls, real video/audio rendering, modifying canonical user assets, or Step 37+ full regression & release audit.

---

## 2. Canonical Synthetic Test Project ("The Last Signal")

All integration fixtures use synthetic, non-copyrighted fixture data clearly marked `SYNTHETIC_FIXTURE` (never claiming real generated media):
- **Premise:** During a storm, engineer Mara (`CHAR-001`) at remote communications station `LOC-001` (`Control Room`, `Transmitter Bay`) receives an unexpected signal on disconnected receiver `PROP-001`, crosses to the transmitter bay, and discovers relay cable `PROP-002` reconnected.
- **Connected Chain:** `SCN-001..SCN-002` -> `SHT-001..SHT-003` -> `Prompt v1.0` -> `SEQ-001` (`CLP-001..CLP-003`, `HND-001..HND-002`) -> `RUN-001` / `CND-001` (synthetic) -> `REV-001` -> `EDT-001` -> `AUD-001` / `LOOK-001` -> `PKG-001`.

---

## 3. Cross-Stage Boundaries & Source-of-Truth Invariants

1. **Downstream Never Supersedes Upstream:** Summaries (`PKG-001`, `EDT-001`) never silently overwrite `APPROVED` screenplay, `CHAR-###`, `LOC-###`, `PROP-###`, or `templates/film-continuity-ledger.md`.
2. **State Separation:** Keep `Planned`, `Expected`, and `Observed` states distinct; keep `Recommended` separate from `User Selected` and `APPROVED`.
3. **Revision Propagation & Change Isolation:**
   - Local prompt wording edit -> flags only that prompt & package revision; unrelated shots (`SHT-003`) remain untouched.
   - Canon-affecting `CHAR-001` or `SCN-001` change -> requires user approval (`AWAITING_APPROVAL`) before propagating; marks dependent downstream records stale without silently overwriting them.
4. **Read-Only Validation:** Integration tests never mutate authoritative source records.

---

## 4. Execution Modes & Reproducibility

- **Automated Executable Integration (`tests/integration/test_pipeline_integration.py`):** Run via `python -m unittest discover -s tests/integration -p "test_*.py" -v` to verify cross-resource ID resolution, parent/child chains, stale-revision detection, change isolation, and negative failure propagation.
- **Live LLM / Media Execution:** Explicitly classified `NOT RUN` when no live LLM harness or rendered media is present.

