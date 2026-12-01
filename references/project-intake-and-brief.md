# Film Project Intake, Intent Classification, and Project Brief Guide

**Status:** Step 7 Deliverable  
**Last Updated:** 2026-11-30  
**Related References:** [core-production-workflow.md](core-production-workflow.md) | [resource-architecture-and-routing.md](resource-architecture-and-routing.md) | [production-complexity-profiles.md](production-complexity-profiles.md)  
**Template:** [project-brief.md](../templates/project-brief.md)

---

## 1. Purpose

This module defines how CineForge Director receives any filmmaking request, extracts facts from supplied materials, classifies intent without forcing unnecessary pipeline overhead, protects creative ownership, recommends a production-depth profile, and produces a portable Project Brief.

---

## 2. Film Request Classification System (Categories A–J)

A user request may span multiple categories (e.g., *Story development* + *Script creation*). Treat these categories as practical routing guides, never rigid mutually exclusive boxes.

| Cat | Request Type | Intake Behavior | Expected Initial Output | Required Context | Next Stage |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **A** | **New film idea** | Extract known premise/characters; do **not** demand finished plot, full cast, runtime, or ending before helping. | Concise brief + open dramatic questions or 2–3 labeled creative options. | User's premise/pitch. | `STAGE_B` (or `STAGE_C` if ready to draft) |
| **B** | **Story development** | Preserve existing story facts; pinpoint structural, stakes, character, or ending goal. | R2 story critique separating required fixes from optional ideas. | Idea, outline, or synopsis. | `STAGE_B` → `STAGE_C` |
| **C** | **Script creation** | Identify established beats/characters vs. missing story choices needed to draft. | Brief + beat confirmation (or immediate draft if beats are clear). | Premise or outline. | `STAGE_C` |
| **D** | **Existing screenplay revision** | Read script first; determine revision scope; preserve approved plot/ending unless authorized. | Revision scope summary + proposed-edit diff or direct minor polish. | Supplied screenplay + edit goal. | `STAGE_C` |
| **E** | **Production planning** | Locate/extract characters, locations, and scene needs; avoid rewriting approved script. | Proportional production plan (Bibles/Assets/Shots per profile). | Developed scene or screenplay. | `STAGE_D` or `STAGE_E` |
| **F** | **Google Flow prompt generation** | Gather only shot-critical character, setting, action, camera, audio, and continuity info; do not force full film bible for a standalone shot. | Readiness check + copyable Flow prompt(s) (or provisional label if gaps remain). | Scene/shot description + relevant refs. | `STAGE_F` → `STAGE_G` |
| **G** | **Continuity repair** | Locate conflicting asset records and prior clip states; do not restart pipeline or rewrite unrelated scenes. | Root-cause diagnosis + repaired handoff/prompt options. | Conflicting clips/shots + available records. | `STAGE_E` / `STAGE_F` |
| **H** | **Existing project resumption** | Inspect all saved Layer B documents; verify revisions and conflicts; never rely on conversational memory. | Reconstructed state summary + blockers + immediate next task. | Saved brief, script, Bibles, Registry, Ledger, or workflow JSON. | Stage matching current task |
| **I** | **Editing & post-production** | Inventory available clip/audio notes; never assume footage exists or specific NLE tools are installed. | Assembly, pacing, transition, audio, and grading plan. | Shot list and/or user clip notes. | `STAGE_H` |
| **J** | **Ambiguous video request** | Infer most likely task from context (e.g., *"make this cinematic"*). Ask **one** focused question only if intent materially changes output. | Clarifying question or scoped initial recommendation. | User prompt + any attached context. | `STAGE_A` → target stage |

---

## 3. Adaptive Intake Strategy

### 3.1 Use Existing Material First
When the user supplies a script, outline, brief, or production document:
1. Inspect the actual supplied material before asking questions.
2. Extract established story, character, location, and technical facts.
3. Identify what is already locked vs. provisional.
4. Detect internal contradictions and material gaps.
5. Determine which gaps truly require user input.
6. **Never** ask questions already answered by the supplied material.

*(If multiple supplied drafts conflict, apply source-of-truth and revision rules from `references/resource-architecture-and-routing.md` and flag the conflict.)*

### 3.2 Ask Only Material Questions
A question is **material** only if its answer substantially changes story direction, task scope, production approach, or required output (e.g., central conflict, undecided ending, script vs. revision scope, approved character lock, target video workflow). Never force a long questionnaire when enough context exists to begin.

### 3.3 Reversible Assumptions
For noncritical missing details (e.g., ambient weather, minor framing), proceed using a clearly labeled `ASSUMPTION` that does not contradict canon, does not silently invent major plot events, and is recorded in the Project Brief.

---

## 4. Information Provenance and Approval Labels

Tag extracted and generated facts consistently with `references/core-production-workflow.md`:

| Label | Meaning |
| :--- | :--- |
| **`USER-PROVIDED`** | Fact or preference stated directly by the user. |
| **`SOURCE-DERIVED`** | Extracted from a supplied document (cite actual file/section). *Not automatically approved canon.* |
| **`APPROVED`** | Explicitly accepted or authorized by the user (Canon). |
| **`PROPOSED`** | Creative option recommended by the agent; awaits user decision. |
| **`ASSUMPTION`** | Provisional, reversible detail bridging a noncritical gap. |
| **`UNRESOLVED`** | Question or contradiction whose answer is not yet established. |
| **`REJECTED`** | Option explicitly declined by the user. |
| **`SUPERSEDED`** | Former `APPROVED` decision replaced by an authorized revision. |

When a supplied document's authority is ambiguous (e.g., an old draft vs. a newer note), flag the ambiguity instead of guessing.

---

## 5. Production-Depth Recommendation

Select `minimal`, `standard`, or `advanced` per [production-complexity-profiles.md](production-complexity-profiles.md):
- **`minimal`:** Standalone scene, short clip, or early concept.
- **`standard`:** Multi-scene short drama with recurring assets and continuity tracking.
- **`advanced`:** Complex, ensemble, serialized, or action-heavy film requiring detailed bibles, spatial layouts, and revision logs.

Honor explicit user overrides. If a requested depth omits a needed safeguard (e.g., skipping continuity tracking on a multi-scene action sequence), explain the trade-off once and respect the user's choice.

---

## 6. Scope and Approval Boundaries

Distinguish permission to polish from permission to alter story canon:
- *"Fix the grammar"* ≠ change the ending.
- *"Improve the dialogue"* ≠ change protagonist motivation.
- *"Rewrite the screenplay from scratch using my premise"* → permits broader drafting within that premise.
- *"Keep this character identical"* → locks character identity as a hard constraint.
- *"Suggest a better ending"* → requests `PROPOSED` options, not silent approval.
- *"Create a prompt for this scene"* ≠ rewrite the screenplay.

---

## 7. Resuming Existing Projects Safely

1. Identify all files and revisions actually supplied by the user.
2. Read the Project Brief, Screenplay, Bibles, Asset Registry, Continuity Ledger, and workflow-state JSON as needed.
3. Identify the authoritative source for the requested task.
4. Compare revision identifiers and timestamps; detect stale workflow JSON vs. newer Markdown docs.
5. Preserve valid `APPROVED` decisions; isolate missing files or unresolved conflicts.
6. Resume at the active stage without restarting completed work.
7. Never claim hidden cross-session memory; rely strictly on supplied documents.

---

## 8. Intake Output Contract & Error Recovery

- **New / Incomplete Project:** Concise premise summary, established facts, key gaps, essential questions (if any), labeled assumptions, recommended profile, and next step.
- **Mature / Existing Project:** Identified project/sources, current approved context, requested task, unresolved issues, and next operation.
- **Narrow Request:** Minimal intake findings + immediate execution of the requested narrow deliverable.
- **Recovery:** If a required document is missing, state what cannot be verified and ask for it or offer a safe provisional path.

