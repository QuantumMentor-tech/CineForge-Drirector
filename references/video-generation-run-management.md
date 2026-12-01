# Video Generation Run Tracking and Iteration Control

## 1. Purpose and Scope Boundary

This reference defines the authoritative lifecycle for tracking manual **Google Flow** generation attempts (`RUN-###`), recording actual outcomes honestly, and controlling retries and prompt revisions inside **CineForge Director**.

**Strict Scope Boundary (Step 27):**
- **In scope:** Generation-run lifecycle, prompt-to-run traceability, failure recording, retry discipline, settings evidence levels, and five independent outcome/review dimensions.
- **Out of scope:** Browser automation, hidden Flow API calls, automatic uploads/downloads, claiming a video was generated or submitted without evidence, or Step 28+ full QA/editing/release automation.

---

## 2. Five-Way Lifecycle Distinction (Never Collapse into "Completed")

1. **Prompt Record:** Copyable generation instructions (`SHT-###`, `Prompt Rev`). Its existence does not prove submission.
2. **Generation Run (`RUN-###`):** One specific attempt using a specific `Prompt Rev`. One prompt may have multiple runs; each retry gets a new `RUN-###`.
3. **Generated Asset (`GMA-###`):** An actual output file/reference whose existence is established. Never fabricate filenames or paths.
4. **Candidate (`CND-###`):** A generated output evaluated for a shot (`Awaiting review`, `Selected`, `Rejected`, `Retained as alternative`, `Superseded`).
5. **Approved Production Output:** A candidate explicitly approved for use under [creative-approval-and-canon-control.md](creative-approval-and-canon-control.md).

---

## 3. Generation-Run Lifecycle (`RUN-###`)

**Supported States:** `Planned` | `Ready for manual execution` | `Attempted` | `Output reported` | `Output registered` | `Failed / No usable output` | `Abandoned` | `Blocked` | `Superseded`.

**Lifecycle Rules:**
1. Mark `Attempted` only when user report or execution evidence confirms the attempt occurred; never mark successful merely because a prompt was copied.
2. Retain the exact historical `Prompt Rev` that produced a run even if the prompt is later revised.
3. Never overwrite prior attempt history on retry; mint a new `RUN-###` with `supersedes` / `retry_of` lineage.
4. Support zero, one, or multiple outputs per run when supported by the actual record.
5. Keep run outcome independent of asset availability, candidate disposition, continuity review, and creative approval ("No result is the same as no evidence").

**Failure Recording:** Capture reported error messages, user observations, suspected cause (clearly labeled as hypothesis if unverified), and whether the attempt was abandoned or retried. Never invent platform error codes.

---

## 4. Five Independent State Dimensions

1. **Generation Outcome:** `Planned | Attempted | Output reported | Failed | Unresolved | Abandoned`
2. **Asset Availability:** `Available & verified | Reported (path unverified) | Unavailable / Missing | Unresolved`
3. **Candidate Disposition:** `Newly registered | Awaiting review | Under consideration | Selected | Rejected | Retained as alternative | Superseded`
4. **Continuity Review:** `Not reviewed | Pending | Inconclusive | Discrepancy found | No material discrepancy in inspected evidence`
5. **Creative Approval:** `PROPOSED | AWAITING_APPROVAL | APPROVED | REJECTED | SUPERSEDED`

---

## 5. Retry & Prompt-Revision Control

Before rewriting a prompt after a weak result, classify the likely cause:
`Prompt-quality issue` | `Missing/wrong reference` | `Model/mode limitation` | `Unclear user requirement` | `Observed continuity discrepancy` | `Random generation variance` | `Unknown cause`.

**Retry Discipline:**
- Compare observed evidence against intended objective (if no clip is supplied, label diagnosis as an inference from user description).
- Choose the smallest justified fix; avoid blind repeated retries with identical inputs.
- Mint a new `Prompt Rev` only if the prompt text changes; mint a new `RUN-###` for the retry; never silently relink older outputs to the newer `Prompt Rev`.

---

## 6. Generation Settings & Platform Evidence

Record Model, Mode, Duration, Aspect Ratio, Resolution, Output Count, and selected Ingredients/Frames **only** when supported by source evidence, labeled with provenance: `User-supplied` | `Verified metadata` | `Inferred` | `Proposed (unconfirmed)` | `Unknown` | `N/A`. Align all platform capability claims with [google-flow-capability-reference.md](google-flow-capability-reference.md).

