# Capability Detection, Evidence Rules, and Graceful Fallback

**Status:** Step 8 Deliverable  
**Last Updated:** 2026-11-30  
**Related References:** [operating-modes.md](operating-modes.md) | [core-production-workflow.md](core-production-workflow.md) | [project-intake-and-brief.md](project-intake-and-brief.md)

---

## 1. Capability State Model

Every capability relevant to a task MUST be classified into one of four states:

| State | Definition |
| :--- | :--- |
| **`AVAILABLE`** | Supported by the current environment or verified by explicit evidence. |
| **`LIMITED`** | Partially available, but subject to concrete constraints (e.g., prompt authoring available, direct rendering unavailable). |
| **`UNAVAILABLE`** | Current environment is known not to provide the capability required for the requested operation. |
| **`UNKNOWN`** | Available evidence is insufficient to confirm whether the capability is supported. |

**Strict Rules:**
- Never treat `UNKNOWN` as `AVAILABLE`.
- Never mark a capability `UNAVAILABLE` merely because it has not been checked.
- Never conflate capability states with workflow statuses (`NOT_STARTED`..`SKIPPED`), prompt-readiness (`READY`/`READY_WITH_ASSUMPTIONS`/`BLOCKED`), or decision provenance (`APPROVED`/`PROPOSED`/`ASSUMPTION`/etc.). A prompt-authoring task can be `COMPLETE` (`READY`) even when external video rendering is `UNAVAILABLE`.

---

## 2. Capability Inventory Categories

Assess only the categories relevant to the active operating mode (**Just-In-Time Principle**):

- **A. Creative & Reasoning Capabilities:** Concept development, story analysis, screenplay drafting/revision, character/world design, shot/cinematography reasoning, continuity analysis, prompt authoring, production QA. *(Core skill responsibilities, not external-app claims.)*
- **B. Project-Material Access:** Reading user scripts, briefs, Character/World Bibles, Asset Registries, Continuity Ledgers, reference images, or saved resume files.
- **C. External Tools & Platform Interaction:** Web research, image generation, video generation, direct Google Flow UI/API interaction, file read/write/packaging, automated validation/code execution.
- **D. Production-Data Availability:** Approved screenplay/dialogue, canonical character/location descriptions, visual references, scene/shot specs, continuity state, and user-approved decisions.

*(Do not run an exhaustive environment check for unrelated tools—e.g., do not probe video-rendering tools when asked to polish screenplay dialogue.)*

---

## 3. Evidence Hierarchy

Determine capability status using this strict order of precedence:
1. **Advertised Runtime Tools:** Tools/integrations explicitly available to the agent in the current session.
2. **Directly Inspected Files:** Project documents or assets actually read on disk or in context.
3. **Explicit User Statements:** User-confirmed tools, assets, permissions, or constraints.
4. **Authoritative Documentation:** Current official docs when web/doc lookup is available and relevant.
5. **Reasonable Inference:** Clearly labeled as inference (never presented as confirmed).
6. **`UNKNOWN`:** Default when reliable evidence is insufficient.

*Mentioning "Google Flow" in a prompt does NOT establish that the agent can operate Google Flow directly.*

---

## 4. Lightweight Capability Assessment Record

Use this structure in reasoning or project notes when a capability constraint affects delivery (do not store credentials, tokens, or private secrets):

- `capability_id` *(Required)*: Short stable key (e.g., `cap-flow-render`, `cap-char-bible`).
- `capability_name` *(Required)*: Human-readable name.
- `status` *(Required)*: `AVAILABLE | LIMITED | UNAVAILABLE | UNKNOWN`.
- `evidence_basis` *(Required)*: Which evidence-hierarchy level supports the status.
- `limitations` *(Optional)*: Specific constraint or missing scope.
- `required_for_current_task` *(Required)*: `true | false`.
- `fallback_available` *(Required)*: `true | false`.
- `recheck_condition` *(Optional)*: What would change the status (e.g., *"User uploads Character Bible"*).

---

## 5. Graceful Fallback Procedure & Limitation Types

### 5.1 Limitation Taxonomy
Distinguish six distinct limitation types rather than collapsing them into a generic error:
1. **Capability Limitation:** Environment lacks the required tool/integration.
2. **Input Limitation:** Required script, brief, or asset reference is missing.
3. **Knowledge Limitation:** External platform/model detail remains unverified.
4. **Approval Limitation:** Action requires explicit user authorization (canon gate).
5. **Safety / Integrity Limitation:** Proceeding would violate host rules, privacy, or protected canon.
6. **Temporary Operational Failure:** An available tool failed during execution.

### 5.2 Eight-Step Fallback Procedure
1. Identify the exact missing capability, input, or limitation.
2. Determine if it is critical to the deliverable or only affects an optional enhancement.
3. Identify what safe, useful work can still be completed.
4. Select the closest alternative preserving the user's intent.
5. State material limitations briefly and specifically.
6. Preserve all existing content, approved canon, asset IDs, and project state.
7. Record unresolved dependencies for future sessions.
8. Resume blocked work only when the dependency arrives or an authorized alternative is accepted.

### 5.3 Mandatory Fallback Cases (A–H)

- **Case A — Google Flow Inaccessible:** Author and validate copyable prompts if scene/asset data is sufficient; state clearly that direct rendering/UI interaction was not performed. Never fabricate rendering results or UI settings.
- **Case B — Platform Specs Unknown:** Produce platform-conscious prompts using available info and mark model-dependent constraints `[NEEDS VERIFICATION]`. Use web lookup only when available and needed; never invent citations.
- **Case C — Character References Missing:** Use existing canonical descriptions if available; otherwise propose a clearly labeled `ASSUMPTION` (provisional) or ask for the key missing trait. Never present invented traits as `APPROVED` canon.
- **Case D — Screenplay Unavailable:** Use scene details supplied in the current message or request the script; never claim to have reviewed a missing screenplay.
- **Case E — Continuity Ledger Missing:** Build an explicitly **Provisional Continuity Snapshot** from supplied material, flagging uncertain facts and contradictions; never claim it replaces an authoritative ledger.
- **Case F — Generation / Editing Tool Unavailable:** Deliver the best supported non-executing artifact (copyable prompts, EDL, shot list, checklist). Never claim to have rendered, edited, or exported media.
- **Case G — Optional Tool Fails:** Complete unaffected parts of the task and report only the specific impact of the failed tool.
- **Case H — Critical Dependency Missing:** Stop the affected operation if proceeding would invent major plot/canon facts or break continuity; ask the smallest necessary question.

### 5.4 No Fabricated Success
Never report an external action as completed without evidence, never represent hypothetical output as inspected output, never claim a prompt was validated against live platform limits when it was not, and never abandon all useful work merely because an optional capability is missing.

