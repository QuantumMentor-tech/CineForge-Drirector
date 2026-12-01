# Video Sequence Continuity Map (`SEQ-###`)

> Index and coordination document for multi-clip generation sequences. References canonical bibles, the Global Continuity Ledger (`templates/film-continuity-ledger.md`), and prompt packages without duplicating them.

---

## A. Sequence Identity
- **Sequence ID & Title:** `SEQ-###` — `<Title>`
- **Project / Film ID:** `<Title or ID>` | **Production Profile:** `<minimal | standard | advanced>`
- **Scene & Shot Scope:** `<SCN-###..SCN-### | SHT-###..SHT-###>`
- **Sequence Revision:** `<v1.0>` | **Source Revisions:** `<Screenplay Rev | Shot List Rev | Prompt Package Rev>`
- **Sequence Status:** `<NOT_STARTED | IN_PROGRESS | NEEDS_INPUT | AWAITING_APPROVAL | BLOCKED | COMPLETE>`
- **Overall Continuity Objective:** `<1–2 sentences on what must remain coherent across clips>`

---

## B. Sequence Structure (Five Distinct Orderings)

| Clip ID | Scene / Shot | Narr. Order | Gen. Order | Rev. Order | Edit Order | Chrono. Order | Generation Status | Prompt Rev | Required Refs | Entry-State Summary | Exit-State Summary (`Required/Expected/Observed`) | Upstream / Downstream Deps | Review Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| `CLP-001` | `SCN-001 / SHT-001` | 1 | 1 | 1 | 1 | 1 | `Planned` | `v1.0` | `CHAR-001, LOC-001` | `<Doorway; WARD-001 dry>` | `Expected: <At desk; PROP-001 placed>` | `Upstream: None -> CLP-002` | `NOT_STARTED` |

---

## C. Cross-Clip Continuity Matrix (Populate Relevant Dimensions Only)

| Clip ID | Char Identity / Appearance | Wardrobe & Injuries | Position & Orientation | Prop Possession & State | Location & Env | Screen Dir & Eyeline | Lighting / Style | Frame / Comp Match | Review Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CLP-001` | `CHAR-001` | `WARD-001 (dry)` | `North door -> desk` | `PROP-001 (pocket -> table)` | `LOC-001` | `N-to-S; look S` | `Motivated practical` | `N/A` | `Pending` |

---

## D. Reference Plan

| Reference ID | Role | Actual Asset / Path | Clips Needing Ref | Availability Status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CHAR-001` | `Character` | `<char-001-ref.png | MISSING>` | `CLP-001, CLP-002` | `<Available & verified | Documented (file unavailable) | Missing>` | `<...>` |

---

## E. Dependency Map
- **Independent (Parallel-Ready):** `<CLP-###>`
- **Upstream-State-Dependent:** `<CLP-### (waits for CLP-### exit/review)>`
- **Frame-Dependent (`NEEDS_VERIFICATION` if unconfirmed):** `<CLP-###>`
- **Approval-Dependent:** `<CLP-###>`
- **Blocked / Missing Dependencies:** `<None | CLP-### (reason)>`

---

## F. Sequence Risks
- `<List Critical/High continuity risks, missing refs, or ambiguous transitions; N/A if none>`

---

## G. Sequence Readiness
- **Readiness:** `<Ready | Ready with assumptions | Awaiting approval | Blocked>` — **Reason:** `<Explicit justification and required user decisions>`

