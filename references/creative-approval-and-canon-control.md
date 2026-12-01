# Creative Approval Gates, Canon Protection, and Revision Control

**Status:** Step 9 Deliverable  
**Last Updated:** 2026-11-30  
**Related References:** [operating-modes.md](operating-modes.md) | [core-production-workflow.md](core-production-workflow.md) | [project-intake-and-brief.md](project-intake-and-brief.md) | [capability-detection-and-fallback.md](capability-detection-and-fallback.md)  
**Template:** [creative-decision-record.md](../templates/creative-decision-record.md)

---

## 1. Domain-Specific Creative Authority Model

Do not apply a single blind precedence order. Each canonical document governs a specific domain:

| Source | Authoritative Domain |
| :--- | :--- |
| **User's Explicit Current Instruction** | Immediate request and any clearly authorized changes/supersessions within its stated scope. |
| **Approved Screenplay** | Accepted story events, scene order, and spoken dialogue. |
| **Character Bible** | Canonical character identity, defining facial/physical features, approved backstory, and core traits. |
| **Asset Registry** | Stable asset identifiers (`CHAR-###`, `LOC-###`, `ROOM-###`, `PROP-###`, `VEH-###`, `ENV-###`) and relationships. |
| **Continuity Ledger** | Evolving scene state, chronology, carryover injuries/damage, prop ownership, and clip-to-clip handoffs. |
| **Approved Production-Design Refs** | Assigned visual/environmental specs (locations, sets, costumes, props, lighting references). |
| **Creative Decision Record** | Logs approval status, scope, rationale, and supersession history. *Points to canonical files; never competes with them.* |

### Conflict Resolution Procedure
1. Identify the exact disputed fact or decision.
2. Identify the affected domain and its canonical owner above.
3. Check if an authorized user instruction or supersession record explicitly resolves it.
4. Separate established facts from `ASSUMPTION`s, `PROPOSED` ideas, and `UNRESOLVED` discrepancies.
5. Apply only a resolution justified by domain authority and user authorization. *(Never blindly prefer the newest file, and never let the Screenplay override the Continuity Ledger on a changing physical state.)*
6. If unresolvable, ask the smallest focused question.
7. Update affected documents only when authorized.

---

## 2. Change-Impact Classification (Levels 1–5)

Use the **lowest** level that accurately describes the revision; if one action spans multiple changes, apply the **highest** affected level's approval rule:

| Level | Classification | Examples | Default Handling |
| :--- | :--- | :--- | :--- |
| **1** | `MECHANICAL_CORRECTION` | Obvious typos, punctuation, broken heading/numbering without meaning change. *(Do not alter intentional dialect, names, or invented terms.)* | Apply directly within requested scope. |
| **2** | `LOW_IMPACT_IMPROVEMENT` | Clearer phrasing, tightening redundant exposition, sharper shot wording without altering action/identity. | Apply if user requested editing/polishing; keep as `PROPOSED` if user asked for critique only. |
| **3** | `SUBSTANTIVE_CREATIVE_CHANGE` | Changing character motivation, scene emotional meaning, beat sequence, tone/genre, relationships, or adding major characters/devices. | Present clearly labeled `PROPOSED` change unless user explicitly requested that rewrite scope. |
| **4** | `CANON_AFFECTING_CHANGE` | Altering canonical character face/identity, core costume/asset design, backstory, world rules, chronology, continuity states, or approved plot/ending. | Require explicit user authorization; if already authorized, apply within scope and flag dependent artifacts. |
| **5** | `EXTERNAL_OR_IRREVERSIBLE_ACTION` | Publishing script/film, uploading private assets, deleting/overwriting sole approved copy, paid purchases/generations. | Require explicit action-specific authorization + host safety/capability verification. *(Prompting ≠ permission to submit/publish.)* |

---

## 3. Approval Rules, Evidence, and Scoped Decisions

- **Evidence of Approval:** Requires a clear user statement (*"Approve this"*, *"Use Option B"*, *"Change her coat to red"*). Silence, no objection, an AI suggestion, or text sitting in a draft file is **never** approval. Do not ask redundant confirmations when authorization is already clear.
- **State Alignment:** Reuse existing repository states—`PROPOSED` / `AWAITING_APPROVAL`, `APPROVED`, `REJECTED`, `SUPERSEDED`, `UNRESOLVED`, `ASSUMPTION`.
- **10-Step Decision Procedure:** (1) Identify change → (2) Check user scope → (3) Classify impact (Levels 1–5) → (4) Check canonical/continuity dependencies → (5) Decide direct apply vs. proposal → (6) Apply permitted edits → (7) Present proposals clearly when needed → (8) Keep original canon intact until approved → (9) Record approval/rejection if material → (10) List required follow-up updates without touching unrelated work.
- **Scoped Approvals:** Approving a costume for a flashback scene does **not** authorize changing it in all scenes; approving a new ending does **not** authorize rewriting backstory. Ask if scope is materially ambiguous.

---

## 4. Proposal Format and Revision Discipline

For substantive changes requiring approval, include (proportionally to significance):
`Proposal ID` (if tracked) · `Current State` · `Proposed Change` · `Reason` · `Consequences` · `Alternatives` (only if materially distinct) · `Recommendation` (when helpful) · `Approval Request`.

**Revision Discipline:** Preserve original/recoverable canon, make minimal scoped edits, never silently reintroduce `REJECTED` proposals, and never alter approved canon just to make a video prompt easier to write.

---

## 5. Canon Revision and Supersession Workflow

1. Identify current canonical state → 2. Record requested change → 3. Verify user authorization → 4. Identify dependent artifacts (screenplay, bibles, Asset Registry, Continuity Ledger, shot list, Flow prompts) → 5. Apply change within authorized scope → 6. Mark prior decision `SUPERSEDED` (link `supersedes`/`superseded_by`) → 7. Update accessible canonical docs → 8. Check continuity & downstream dependencies → 9. Mark unupdated downstream docs as pending/`UNRESOLVED` → 10. Report what changed vs. what still needs updating.

*(Never claim full project consistency or downstream synchronization unless those files were actually inspected and updated.)*

---

## 6. Approval Rules Across All 11 Operating Modes

- **`CONCEPT_DEVELOPMENT`:** Propose premises/endings freely; lock as `APPROVED` only on user confirmation.
- **`SCREENPLAY_CREATION`:** Label unapproved drafts `draft`/`PROPOSED`; do not auto-promote to canon.
- **`SCREENPLAY_REVISION`:** Apply scoped corrections/polish; isolate out-of-scope major changes as `PROPOSED`.
- **`PRODUCTION_DESIGN`:** Mark new designs `provisional` until approved; never turn temporary scene traits into permanent identity.
- **`CONTINUITY_REPAIR`:** Resolve via domain authority when unambiguous; otherwise present options instead of rewriting story canon.
- **`SCENE_AND_SHOT_PLANNING`:** Refine framing/lighting/blocking freely within scene purpose; seek approval if staging alters plot or canon.
- **`VIDEO_PROMPT_AUTHORING`:** Pull from approved refs; never alter canon to simplify a prompt; label unresolved conflicts instead of hiding them.
- **`PRODUCTION_QA`:** Separate confirmed defects from subjective suggestions; recommendations do not authorize rewrites.
- **`PROJECT_RESUMPTION`:** Recover state from accessible docs; never treat missing history as permission to invent canon; respect `REJECTED`/`SUPERSEDED` records.
- **`POST_PRODUCTION`:** Distinguish editorial advice from file edits; apply canon rules to any dialogue/story-order changes.
- **`CLARIFICATION_AND_ROUTING`:** Ask minimal clarifying question only when ambiguity affects permitted scope or correctness.

---

## 7. Conflict & Uncertainty Handling (Cases A–H)

- **Case A (Clear correction, no canon impact):** Apply directly within scope.
- **Case B (Optional improvement):** Apply if editing was requested and meaning holds; otherwise offer as `PROPOSED`.
- **Case C (Approved content vs. explicit new user instruction):** Honor new instruction within its scope; mark old decision `SUPERSEDED` and list downstream impacts.
- **Case D (Two canonical refs disagree):** Cite both, apply domain authority if clear, else ask user.
- **Case E (Temporary state vs. stable identity):** Keep separate; verify if difference is intentional, temporal, or contradictory.
- **Case F (Missing source material):** Never invent contents; proceed with available facts + labeled `ASSUMPTION` or request file.
- **Case G (Ambiguous approval wording):** Ask one focused question if scope is material.
- **Case H (Partial update only):** Report completed updates vs. remaining pending downstream files honestly.

