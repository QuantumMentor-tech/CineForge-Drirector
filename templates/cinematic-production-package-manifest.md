# Cinematic Production Package Manifest (`PKG-###`)

> Concise end-to-end integration manifest connecting screenplay, scene breakdowns, shots, Google Flow prompts, and sequence continuity handoffs. Uses stable IDs and revision pointers rather than duplicating bibles, prompts, or the Global Continuity Ledger.

1. **Project Identity:** `<Film / Project Title & ID>` | **Production Profile:** `<minimal | standard | advanced>`
2. **Package Identity:** `PKG-###` | **Revision:** `<v1.0>` | **Workflow Status:** `<NOT_STARTED | IN_PROGRESS | NEEDS_INPUT | AWAITING_APPROVAL | BLOCKED | COMPLETE>`
3. **Source Material:** **Screenplay:** `<Draft / Rev>` (`<APPROVED | PROPOSED | SOURCE-DERIVED>`) | **Canon Refs:** `<Character Bible | Visual Design | World Bible | Location Bible | Asset Registry | Continuity Ledger>`
4. **Scene Inventory (`SCN-###`):** `<SCN-001 (Rev, Breakdown/Brief Ref, Readiness)>`
5. **Shot Inventory (`SHT-###`):** `<SHT-001..SHT-### (Shot List Rev, Readiness)>`
6. **Prompt Inventory:** `<SHT-### -> Prompt Rev (Copyable Prompt Location, Mode, Prompt Readiness)>`
7. **Sequence Inventory (`SEQ-###`, `CLP-###`, `HND-###`):** `<SEQ-001 (Narr. Order vs. Gen. Order, Clip Status: Planned / Generated-Unreviewed / Generated-Reviewed)>`
8. **Reference Manifest Summary:** `<CHAR-### / LOC-### / PROP-### — Actual Asset/Path & Availability: Available | Supplied | Missing | Unresolved>`
9. **Continuity Dependencies:** `<Key entry/exit & HND-### requirements; Flagged Critical/High risks>`
10. **Capability Notes:** **Capability Ref:** [google-flow-capability-reference.md](../references/google-flow-capability-reference.md) (`Last Verified: 2026-12-01`) | **Unverified (`NEEDS_VERIFICATION`):** `<Model tier, exact duration, resolution, frame limits>`
11. **Approval Record:** `<Approved items vs. PROPOSED / AWAITING_APPROVAL decisions>`
12. **Readiness Assessment:**
    - **Overall Readiness:** `<Ready for production planning | Ready for prompt preparation | Ready for user-led generation (subject to UI settings) | Awaiting approval | Ready with assumptions | Blocked | Awaiting generated-result review | Review not performed>`
    - **Checks Actually Performed:** `<...>` | **Blockers / Unverified Items:** `<...>`
13. **Revision Lineage:** `<Prior PKG-### / source rev -> current rev; Change-Impact Category & affected downstream IDs>`
14. **Next Action:** `<Single next recommended user or workflow action; do not auto-execute Step 27+>`

