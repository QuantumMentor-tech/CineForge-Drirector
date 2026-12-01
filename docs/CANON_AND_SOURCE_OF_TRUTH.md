# Source-of-Truth and Canon Management Guide

CineForge Director separates **canonical ownership** from **downstream summaries and proposals** so edits never silently corrupt your film.

---

## 1. Authoritative Ownership Table

| Domain | Authoritative Owner | Downstream Consumers (May Reference, Never Overwrite) |
| :--- | :--- | :--- |
| **Story Events & Dialogue** | Approved Screenplay | Scene Breakdown, Shot List, Audio Plan, Editorial Plan |
| **Character Identity & Look** | Character Bible (`CHAR-###`) & Visual Design | Scene Breakdown, Flow Prompts, Clip Reviews, Grading |
| **World Rules & Locations** | World Bible (`WR-###`) & Location Bible (`LOC-###`) | Scene Breakdown, Shot List, Ambience Plan, Look Bible |
| **Props, Vehicles & Wardrobe** | Production Asset Registry (`PROP-###`, `VEH-###`, `WARD-###`) | Continuity Ledger, Flow Prompts, Clip Reviews |
| **Evolving Story State** | Global Continuity Ledger | Sequence Continuity Map (`SEQ-###`), Clip Handoffs (`HND-###`) |
| **Visual Look & Finishing** | Visual-Look Bible (`LOOK-###`) | Shot Grading Records, Sequence Matching Reports |
| **Creative Approvals** | Creative Decision Records ([creative-approval-and-canon-control.md](../references/creative-approval-and-canon-control.md)) | All stages |

## 2. Canonical Identity vs. Evolving State
- **Identity (`CHAR-001`, `PROP-001`):** Permanent traits that keep an entity recognizable.
- **State:** Temporary scene conditions (wet coat, cracked compass, disguise, injury) tracked in the Continuity Ledger and clip handoffs.
- **Generated Media Observations:** A discrepancy in a generated video clip is a **production error**, never a new canonical story fact unless explicitly approved by the user.

## 3. Approval Gates & Revision Propagation
- Impact levels: `MECHANICAL_CORRECTION`, `LOW_IMPACT_IMPROVEMENT`, `SUBSTANTIVE_CREATIVE_CHANGE`, `CANON_AFFECTING_CHANGE`, `EXTERNAL_OR_IRREVERSIBLE_ACTION`.
- Substantive/canon changes require explicit user approval (`AWAITING_APPROVAL` -> `APPROVED`).
- Upstream changes flag affected downstream records for **manual/traceable review** (`SUPERSEDED` or stale revision warnings) rather than silently rewriting unrelated scenes or historical `RUN-###` links.

## 4. Conflict Resolution
When two sources disagree (e.g., Character Bible vs. working prompt, or two conflicting look references), surface both sources, block downstream `READY` status if critical, and request user resolution.

