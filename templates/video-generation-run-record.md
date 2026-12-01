# Video Generation Run Record (`RUN-###`)

> Records one specific generation attempt and its actual known outcome. Never fabricate filenames, timestamps, model settings, or execution evidence.

---

## A. Run Identity
- **Run ID:** `RUN-###` | **Project / Film ID:** `<Title or ID>`
- **Scene / Shot / Sequence:** `SCN-###` | `SHT-###` | `SEQ-###`
- **Source Prompt ID & Historical Revision:** `<Prompt ID> (Rev <v>)` *(Retain original rev even if prompt later changes)*
- **Run Status:** `<Planned | Ready for manual execution | Attempted | Output reported | Output registered | Failed / No usable output | Abandoned | Blocked | Superseded>`
- **Lineage:** `<Initial | retry_of: RUN-### | supersedes: RUN-###>`

---

## B. Intended Generation
- **Purpose & Expected Visual Result:** `<1–2 sentences>`
- **Intended Mode & Model (with Evidence Level):** `<Text-to-Video | Ingredients | Frames>` | `<Model or Unknown>` (`<User-supplied | Proposed (unconfirmed) | Unknown>`)
- **Required Reference Assets:** `<CHAR-### / LOC-### / PROP-### or None>`
- **Material Continuity Requirements:** `<Opening/ending constraints>`
- **Relevant Settings (Known Only):** `<Duration / Aspect Ratio / Resolution / Outputs — leave Unknown if unconfirmed>`

---

## C. Execution Evidence
- **Attempt Reported by User?** `<No (Planned only) | Yes — user report | Yes — verified log>`
- **Attempt Date / Time (if known):** `<YYYY-MM-DD | Unknown>`
- **Information Source:** `<User report | Verified metadata | N/A>`
- **Unknown Execution Details:** `<List settings or logs not supplied>`

---

## D. Actual Results
- **Usable Output Reported?** `<Yes | No | Unresolved>`
- **Output Reference(s) (`GMA-###` / Filename / Path):** `<None | GMA-### (<filename/path>)>`
- **User Observations:** `<Exact user-supplied description; clearly separate from independent inspection>`
- **Reported Errors / Failures:** `<None | Exact reported error or Unknown>`
- **Asset Registration Status:** `<Unregistered | Registered (available) | Registered (path unverified) | Unavailable>`
- **Continuity Review Status:** `<Not reviewed | Pending | Discrepancy found | No material discrepancy in inspected evidence>`

---

## E. Outcome & Follow-Up
- **Result Disposition:** `<Pending | Candidate created (CND-###) | Failed — retry planned | Abandoned>`
- **Suspected Root Cause (if weak/failed):** `<Prompt-quality | Missing/wrong ref | Model/mode limit | Unclear req | Continuity discrepancy | Variance | Unknown>` *(Label as Hypothesis unless verified)*
- **Recommended Next Step & Prompt Revision Needed?** `<Yes (new Prompt Rev + new RUN-###) | No | Verify UI settings>`
- **Approval Needed & Linked Review (`REV-###`):** `<None | Approval item | REV-###>`

---

## F. Provenance & History
- **Observed Facts vs. User Reports vs. Inferences vs. Assumptions:** `<Explicitly separate sources>`
- **Related Runs:** `<Earlier/later RUN-###>`

