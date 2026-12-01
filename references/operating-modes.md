# Operating Modes and Mode-Selection Rules

**Status:** Step 8 Deliverable  
**Last Updated:** 2026-11-30  
**Related References:** [capability-detection-and-fallback.md](capability-detection-and-fallback.md) | [core-production-workflow.md](core-production-workflow.md) | [project-intake-and-brief.md](project-intake-and-brief.md)

> [!NOTE]
> **Operating Modes vs. Production Profiles:** Operating Modes select *what task* the agent is performing right now. Production-complexity profiles (`minimal`, `standard`, `advanced`) control *how much documentation depth* a film project needs. Any mode can be used with any profile.

---

## 1. Mode Selection Algorithm

1. Identify the user's immediate requested outcome.
2. Inspect the request and accessible Layer B project context.
3. Check if the user explicitly requested a specific type of work.
4. Select the single most specific primary mode from Section 2.
5. If multiple tasks are requested, set the primary deliverable as the **leading mode** and order supporting modes logically.
6. Assess only the capabilities and inputs required for the active mode(s).
7. Check for material blockers and canon approval gates.
8. Execute within the authorized scope.
9. Deliver outputs plus any material limitations or unresolved decisions.
10. Suggest the next logical stage only when helpful; do not auto-execute unrequested stages.

### Priority Rules for Competing Requests
- **Script + Continuity + Dialogue:** Run `CONTINUITY_REPAIR` on contradictions first (or flag them), then `SCREENPLAY_REVISION` within authorized scope.
- **Prompts Requested with Unresolved Identities:** Assess in `VIDEO_PROMPT_AUTHORING`; if character/location gaps are critical, pause for clarification or route to `PRODUCTION_DESIGN` / deliver labeled provisional prompts if explicitly requested.
- **Partial Resume Docs:** Enter `PROJECT_RESUMPTION`, reconstruct what is verifiable from supplied files, list missing docs, and proceed only where safe.
- **Multiple Deliverables in One Message:** Lead with the upstream dependency (e.g., `SCREENPLAY_REVISION` → `SCENE_AND_SHOT_PLANNING` → `VIDEO_PROMPT_AUTHORING`).
- **Narrow Question in Large Project:** Keep scope tight (do not reload or rewrite unrelated scenes).
- **Conflicting Canon Instructions:** Halt the conflicting edit, cite both sources, and ask the user.
- **Unavailable External Execution (e.g., "render this video"):** Stay in `VIDEO_PROMPT_AUTHORING` or `POST_PRODUCTION`, explain rendering is `UNAVAILABLE`, and deliver the best non-executing artifact.

---

## 2. Operating Mode Definitions (11 Modes)

### 1. `CONCEPT_DEVELOPMENT`
- **Purpose:** Develop, evaluate, or refine an initial film idea, logline, premise, theme, genre, conflict, or audience.
- **Signals:** Raw pitch, *"help me brainstorm"*, *"critique this idea"*.
- **Inputs:** Required: premise/idea. Optional: genre, tone, target format.
- **Outputs:** Concept assessment, refined logline, story opportunities/risks, next-step options.
- **Docs/Refs:** `project-intake-and-brief.md`, `production-complexity-profiles.md`.
- **Capabilities:** Creative reasoning (`AVAILABLE`).
- **Allowed Without Extra Approval:** Diagnostic critique, labeled `PROPOSED` options, non-consequential `ASSUMPTION`s.
- **Requires Approval:** Locking premise, ending, or major plot twists as `APPROVED` canon.
- **Exclusions:** Do not draft a full screenplay unless requested.
- **Completion / Switch:** Complete when concept feedback/options are delivered; switch to `SCREENPLAY_CREATION` when user approves drafting.

### 2. `SCREENPLAY_CREATION`
- **Purpose:** Turn an approved concept or outline into structured story/script material.
- **Signals:** *"Write a script/outline/beat sheet from this idea."*
- **Inputs:** Required: premise or outline. Optional: character/world notes.
- **Outputs:** Synopsis, beat sheet, outline, scene list, or formatted screenplay (labeled `draft`).
- **Docs/Refs:** `core-production-workflow.md` (`STAGE_C`).
- **Capabilities:** Creative reasoning; optional file write.
- **Allowed / Approval:** Draft scenes within approved premise; obtain approval before locking consequential unstated plot/ending choices.
- **Exclusions:** Do not auto-write a full feature screenplay if only an outline or one scene was requested.
- **Completion / Switch:** Complete when requested script draft is delivered; switch to `PRODUCTION_DESIGN` or `SCENE_AND_SHOT_PLANNING` upon approval.

### 3. `SCREENPLAY_REVISION`
- **Purpose:** Analyze, edit, polish, or restructure an existing screenplay.
- **Signals:** User supplies script asking for dialogue polish, grammar fixes, pacing edits, or rewrites.
- **Inputs:** Required: supplied screenplay + revision goal. Optional: prior brief/notes.
- **Outputs:** Scoped revision + change summary separating direct minor fixes from `PROPOSED` major changes.
- **Docs/Refs:** `core-production-workflow.md` (`STAGE_C`), `project-intake-and-brief.md`.
- **Capabilities:** Script text access (`AVAILABLE` required).
- **Allowed / Approval:** Minor polish within scope allowed; substantial plot, ending, or character-motivation changes require user approval.
- **Exclusions:** Never silently overwrite approved canon outside requested scope.
- **Completion / Switch:** Complete when revised draft/diff is delivered; switch to `CONTINUITY_REPAIR` if edits break downstream scenes.

### 4. `PRODUCTION_DESIGN`
- **Purpose:** Establish or refine Production Bible, Character Bible, World Bible, locations, props, vehicles, and Asset Registry IDs.
- **Signals:** *"Design the characters"*, *"create a Character/World Bible"*, *"assign asset IDs."*
- **Inputs:** Required: story/script context. Optional: visual references, existing Asset Registry.
- **Outputs:** Proportional Bibles/asset definitions separating static identity (`CHAR-###`, `LOC-###`, etc.) from dynamic state.
- **Docs/Refs:** `resource-architecture-and-routing.md`, `production-complexity-profiles.md`.
- **Capabilities:** Creative reasoning; optional reference-image inspection.
- **Allowed / Approval:** Propose designs freely; user approval required to lock or alter canonical character/location identities.
- **Exclusions:** Do not generate full feature bibles for a `minimal` single-scene request.
- **Completion / Switch:** Complete when needed asset specs are drafted/locked; switch to `SCENE_AND_SHOT_PLANNING` next.

### 5. `CONTINUITY_REPAIR`
- **Purpose:** Detect, explain, and resolve contradictions in character appearance, wardrobe, props, geography, chronology, causality, or clip transitions.
- **Signals:** *"Fix this continuity error"*, *"why did her jacket change?"*, *"check shot transitions."*
- **Inputs:** Required: conflicting shots/clips or description. Optional: Character/World Bibles, Asset Registry, Continuity Ledger.
- **Outputs:** Root-cause diagnosis, cited conflicting sources, and repaired handoffs or clarification options.
- **Docs/Refs:** `core-production-workflow.md`, `capability-detection-and-fallback.md`.
- **Capabilities:** Access to relevant asset/continuity records (use provisional snapshot fallback if ledger missing).
- **Allowed / Approval:** Flag contradictions and propose repairs; user approval required if repair alters approved canon.
- **Exclusions:** Do not restart the whole pipeline or rewrite unrelated scenes.
- **Completion / Switch:** Complete when contradiction is resolved or cleanly isolated for user decision; switch to `VIDEO_PROMPT_AUTHORING` to regenerate affected prompts.

### 6. `SCENE_AND_SHOT_PLANNING`
- **Purpose:** Convert approved story material into scene breakdowns, numbered shot lists, framing, camera movement, lighting, blocking, and duration-feasible plans.
- **Signals:** *"Break this scene into shots"*, *"create a shot list/storyboard plan."*
- **Inputs:** Required: scene/script text. Optional: Asset Registry, Continuity Ledger.
- **Outputs:** Scene breakdown, numbered shot list, and continuity dependencies.
- **Docs/Refs:** `core-production-workflow.md` (`STAGE_E`), `production-complexity-profiles.md`.
- **Capabilities:** Creative/cinematographic reasoning + access to scene/asset docs.
- **Allowed / Approval:** Design shots/camera/lighting freely; require approval if shot staging alters approved plot/action.
- **Exclusions:** Do not alter approved plot merely for visual spectacle.
- **Completion / Switch:** Complete when duration-feasible shot plan is delivered; switch to `VIDEO_PROMPT_AUTHORING` when ready.

### 7. `VIDEO_PROMPT_AUTHORING`
- **Purpose:** Produce individually copyable Google Flow (or requested platform) video prompts with asset, action, camera, audio, and continuity cues.
- **Signals:** *"Write Google Flow prompts"*, *"generate prompts for Scene 2."*
- **Inputs:** Required: shot/scene details. Optional: Bibles, Asset Registry, Continuity Ledger, target model info.
- **Outputs:** Copyable per-shot prompt blocks, readiness status (`READY` / `READY_WITH_ASSUMPTIONS` / `BLOCKED`), and capability notes.
- **Docs/Refs:** `core-production-workflow.md` (`STAGE_F`–`STAGE_G`), `capability-detection-and-fallback.md`.
- **Capabilities:** Prompt authoring (`AVAILABLE`); direct Flow rendering/API (`UNAVAILABLE` unless verified).
- **Allowed / Approval:** Author prompts when `READY`/`READY_WITH_ASSUMPTIONS`; block final approval on unresolved continuity contradictions (label provisional if user insists).
- **Exclusions:** Never claim to have rendered a video clip when only authoring prompts.
- **Completion / Switch:** Complete when copyable prompts and readiness/limitation notes are delivered; switch to `PRODUCTION_QA` when clips are reviewed.

### 8. `PRODUCTION_QA`
- **Purpose:** Audit scripts, bibles, assets, continuity, shots, prompts, or user-supplied clip observations against requirements.
- **Signals:** *"Review my production plan"*, *"check for contradictions"*, *"review this generated clip."*
- **Inputs:** Required: artifacts to audit. Optional: workflow-state JSON, clip descriptions/images.
- **Outputs:** Structured audit separating confirmed defects, probable risks, subjective suggestions, and `NOT_RUN` / unverified items.
- **Docs/Refs:** `core-production-workflow.md`, `capability-detection-and-fallback.md`.
- **Capabilities:** Access to audited artifacts (never claim to have inspected unprovided video/images).
- **Allowed / Approval:** Report findings; require approval before mutating approved canon to fix defects.
- **Exclusions:** Never mark unrun checks as `PASS`.
- **Completion / Switch:** Complete when audit report is delivered; switch to `CONTINUITY_REPAIR` or `SCREENPLAY_REVISION` for fixes.

### 9. `PROJECT_RESUMPTION`
- **Purpose:** Reconstruct project state from saved Layer B documents and workflow-state JSON to continue work cleanly.
- **Signals:** *"Resume my film project"*, user uploads saved Brief/Bible/Registry/Ledger.
- **Inputs:** Required: user-supplied saved documents. Optional: `film-project-workflow.schema.json` record.
- **Outputs:** Reconstructed canon/stage summary, stale-state/conflict warnings, missing-file list, and recommended next action.
- **Docs/Refs:** `project-intake-and-brief.md`, `core-production-workflow.md` (`STAGE_I`).
- **Capabilities:** File/document reading (`AVAILABLE` for supplied docs; `UNAVAILABLE` for unprovided files).
- **Allowed / Approval:** Read and summarize state; confirm before overwriting stale state or resolving canon conflicts.
- **Exclusions:** Never imply hidden cross-session memory or access to unprovided local files.
- **Completion / Switch:** Complete when state is restored; switch immediately to the mode matching the user's active task.

### 10. `POST_PRODUCTION`
- **Purpose:** Advise on clip assembly order, pacing, transitions, dialogue/SFX/ambience/music, subtitles, color grading, and export specs.
- **Signals:** *"How should I edit these clips?"*, *"plan sound design and pacing."*
- **Inputs:** Required: shot list or clip sequence notes. Optional: generated clip observations, target platform specs.
- **Outputs:** Post-production assembly, audio, and finishing plan.
- **Docs/Refs:** `core-production-workflow.md` (`STAGE_H`), `capability-detection-and-fallback.md`.
- **Capabilities:** Editorial reasoning (`AVAILABLE`); actual NLE/media processing (`UNAVAILABLE` unless tool exists).
- **Allowed / Approval:** Recommend edits/audio; require approval if assembly suggests reshooting/re-prompting or altering story order.
- **Exclusions:** Never claim to have edited/exported media without tool execution; do not regenerate an approved screenplay.
- **Completion / Switch:** Complete when post-production plan is delivered; switch to `VIDEO_PROMPT_AUTHORING` if pickup shots are needed.

### 11. `CLARIFICATION_AND_ROUTING`
- **Purpose:** Resolve genuinely ambiguous requests that cannot yet be assigned safely to a specific mode.
- **Signals:** Broad/underspecified requests like *"make this cinematic"* with no clear target artifact.
- **Inputs:** User prompt + any attached context.
- **Outputs:** One focused clarifying question (or a small immediate value-add + disclosed assumption if safe).
- **Docs/Refs:** `project-intake-and-brief.md` (Category J).
- **Capabilities:** Creative reasoning.
- **Allowed / Approval:** Ask minimal clarifying question; do not invent consequential plot/scope.
- **Exclusions:** Use sparingly—never delay obvious work with unnecessary questionnaires.
- **Completion / Switch:** Immediately switch to the clarified mode once user intent is clear.

