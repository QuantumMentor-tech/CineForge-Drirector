# Google Flow Prompt Package

> Preserves production context, reference manifests, capability evidence, and QA checks around one or more `google-flow-video-prompt.md` records without replacing the screenplay, shot list, or Continuity Ledger.

---

## A. Package Identity
- **Project / Film ID:** `<Title or ID>` | **Scene / Sequence Scope:** `<SCN-###..SCN-###>`
- **Package Revision:** `<v1.0>` | **Production Profile:** `<minimal | standard | advanced>`
- **Source References:** `<Screenplay Rev | Scene Breakdown | Film Shot List>`
- **Overall Package Status:** `<COMPLETE | IN_PROGRESS | AWAITING_APPROVAL | BLOCKED | NEEDS_INPUT>`

---

## B. Generation Objective
- `<Sequence-level visual and narrative objective derived from approved scene/shot plans>`

---

## C. Prompt Inventory

| Shot / Prompt ID | Scene & Beat | Prompt Location | Primary Visual Objective | Required References | Mode Requirements | Key Continuity Constraints | Status & Dependencies |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SHT-001` | `SCN-001 / B1` | `<Section / File>` | `<1-line visual goal>` | `<CHAR-001, LOC-001>` | `<Text-to-Video | Ingredients | Frames>` | `<WARD-001 dry; north door entry>` | `<Ready | Ready with assumptions | Blocked>` |

---

## D. Reference-Input Manifest

| Reference ID | Actual Asset (Filename / Path) | Role | Intended Use | Required Consistency | Selection Status | Notes / User Action |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHAR-001` | `<char-001-ref.png | MISSING>` | `Character` | `<Ingredient>` | `<Face, hair, build>` | `<Available | Supplied | Missing | Unresolved>` | `<Drag into Flow Ingredients if available>` |

---

## E. Capability & Setting Record
- **Capability Reference:** [google-flow-capability-reference.md](../references/google-flow-capability-reference.md) (`Last Verified: 2026-12-01`)
- **Confirmed Capabilities Used:** `<e.g., Text-to-Video, Ingredients, Frames>`
- **Unverified / Model-Dependent Settings (`NEEDS_VERIFICATION`):** `<Exact clip durations, max ingredient count, voice-lock across clips, tier quotas>`

---

## F. Sequence Relationships
- **Narrative Order:** `<SHT-001 -> SHT-002 -> SHT-003>`
- **Shared Continuity / Look Rules:** `<Consistent lighting motivation, wardrobe state, screen direction>`
- *(Note: Separate generations do not automatically join seamlessly; verify cut transitions after rendering.)*

---

## G. Review Checklist (12-Dimension Rubric)
- [ ] **Story & Shot Fidelity:** Approved narrative/shot intent preserved
- [ ] **Subject, Location & Asset Clarity:** Identity separated from temporary shot state
- [ ] **Action & Camera Coherence:** Observable action; no conflicting camera cues; clip-feasible pacing
- [ ] **Continuity & Reference Readiness:** Opening/ending states tracked; no fabricated asset uploads
- [ ] **Capability & Copyable Separation:** Settings/notes kept outside copyable prompt; unverified claims marked `NEEDS_VERIFICATION`
- [ ] **Open Approvals:** All `PROPOSED` / `ASSUMPTION` items surfaced

---

## H. Revision History

| Revision | Date | Scope (`Wording` vs. `Canon / Visual / Continuity`) | Summary of Change | Affected Shots |
| :--- | :--- | :--- | :--- | :--- |
| `v1.0` | `<YYYY-MM-DD>` | `Initial Package` | `<Created generation-ready prompt package from approved shot list>` | `SHT-001..SHT-###` |

