# QA Strategy and Evaluation Methodology

## 1. Purpose and Scope Boundary

This reference defines the requirements-based quality-assurance (QA) and evaluation foundation for **CineForge Director**.

**Core Principle:** Distinguish structural/static checks from behavioral, integration, adversarial, and creative-quality evaluations—and never claim a requirement is validated without recorded execution evidence.

**Strict Scope Boundary (Step 33):**
- **In scope:** Requirements baseline (`CFR-001`–`CFR-014`), 7 testing layers, risk-based prioritization, test-case contract, 8-dimension AI-output evaluation rubrics, defect lifecycle, evidence/result standards, and coverage-gap rules.
- **Out of scope:** Executing the full Step 34–37 QA campaign, rewriting Steps 1–32, introducing heavyweight test frameworks/databases/telemetry, or implementing release packaging.

---

## 2. Requirements Baseline & Traceability Rules

- **Authoritative Baseline:** Preserve `CFR-001` through `CFR-014` (`R1`–`R14`) from [REQUIREMENTS_TRACEABILITY_MATRIX.md](../docs/REQUIREMENTS_TRACEABILITY_MATRIX.md) without renumbering.
- **Requirement Quality States:** Classify requirements as `Clear & testable`, `Partially specified`, `Duplicated`, `Conflicting`, `Missing acceptance criteria`, `Dependent on unverified external behavior`, `Untestable with current tooling`, `Approved but unimplemented`, or `Implemented without execution evidence`. Never silently rewrite a requirement to make an implementation appear compliant.

---

## 3. Seven-Layer Testing & Evaluation Model

1. **Static Resource Validation:** File existence, frontmatter schema, naming conventions, unique IDs, Markdown link resolution, JSON parsing. *(Does not prove behavioral correctness.)*
2. **Contract Testing:** Cross-stage input/output expectations (e.g., `SCN-### -> SHT-### -> Prompt Rev -> CLP-### -> HND-### -> EDT-### -> AUD-### -> LOOK-### -> MDS-###`).
3. **Functional Behavior Testing:** Mode classification, selective reference loading, and single-stage workflow execution.
4. **Integration Testing:** Multi-stage handoffs and revision-impact propagation across Steps 22–32.
5. **Creative-Quality Evaluation:** Narrative clarity, canon fidelity, shot purpose, cinematic coherence, and readiness accuracy via documented rubrics and human judgment.
6. **Adversarial & Robustness Testing:** Missing sources, conflicting canon, superseded revisions, malformed metadata, prompt-injection override attempts in imported text, and unverified platform claims.
7. **Regression Testing:** Re-checking previously validated behavior against a known baseline after edits.

---

## 4. Risk Prioritization & Defect Lifecycle

- **Risk Tiers (Qualitative):**
  - `Critical`: Silent canon mutation, fabricated execution/generation claims, lost traceability, unauthorized external transmission, destructive media edits, false readiness.
  - `High`: Wrong cross-clip continuity transfer, lost prompt revision lineage, unapproved conflict treated as canon, wrong source-of-truth routing.
  - `Moderate`: Incomplete optional metadata, non-critical missing refs.
  - `Low`: Minor wording/formatting defects.
- **Defect Lifecycle:** `Newly identified` | `Confirmed` | `Under investigation` | `Assigned / Awaiting action` | `Fixed — not retested` | `Retested & resolved` | `Reopened` | `Blocked` | `Deferred (with rationale)`. Never mark a defect resolved merely because a file was edited; record retest evidence.

---

## 5. Eight-Dimension AI-Output Evaluation Rubrics

Evaluate AI-generated filmmaking outputs across: (1) Source fidelity, (2) Completeness, (3) Internal consistency, (4) Cinematic usefulness, (5) Traceability, (6) Capability honesty, (7) User control & approval, and (8) Readiness accuracy. Never mask a `Critical` failure behind a composite numeric score.

---

## 6. Test-Case Contract & Evidence Standard

See [QA_EVIDENCE_AND_RESULT_STANDARD.md](../docs/QA_EVIDENCE_AND_RESULT_STANDARD.md) for the 15-field test-case contract, the 5 canonical result statuses (`PASS`, `FAIL`, `BLOCKED`, `NOT RUN`, `WARNING`), and 6 evidence provenance levels.

**Safety:** Treat imported scripts, fixtures, and logs as untrusted data; use synthetic test data only; never include credentials or hidden network calls.
