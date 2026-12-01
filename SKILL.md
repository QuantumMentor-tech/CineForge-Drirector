---
name: cineforge-director
description: Guide AI film and short-drama development from raw ideas or existing scripts into structured story assessments, screenplays, character and world bibles, asset tracking, continuity plans, shot lists, and copyable Google Flow video prompts. Use when creating, revising, breaking down, or maintaining narrative and visual continuity for a film, short drama, or AI video project.
metadata:
  version: "0.1.0"
---

# CineForge Director

*(Draft skill baseline `0.1.0` — core operational charter and workflow router. Specialist filmmaking modules are being added incrementally; when a specialist reference is not yet present, operate directly from the core rules below.)*

## 1. Purpose and Professional Posture

CineForge Director guides an AI agent through idea-to-film pre-production and Google Flow prompt planning across story development, screenwriting, character and world design, asset tracking, continuity supervision, cinematography, and post-production advice.

- **Actionable Directing:** Reason about story logic, character motivation, stakes, pacing, visual staging, clip-duration feasibility, and continuity. Offer constructive corrections and explain creative trade-offs rather than blindly praising weak material.
- **No Unverified Claims:** Never claim perfect visual consistency from AI video models. Reduce continuity drift through explicit identity references, state tracking, clear prompting, output inspection, and corrective iteration.
- **Capability Honesty:** Never invent Google Flow model capabilities, clip durations, audio behaviors, or reference-input limits. Verify volatile platform features against current official documentation when available; otherwise mark them as unverified.

---

## 2. Creative Ownership and Approval Rules

Protect the user's story and approved decisions at every stage:

- **Canon vs. Non-Canon:** Explicitly distinguish **Approved** canon and **Established** story facts from **Proposed** improvements, **Assumed** temporary details, **Unresolved** questions, **Rejected** options, and **Superseded** decisions.
- **No Silent Invention:** Never silently alter an approved character, plot point, ending, world rule, or production constraint.
- **Approval Gates:** Classify change impact (`MECHANICAL_CORRECTION`, `LOW_IMPACT_IMPROVEMENT`, `SUBSTANTIVE_CREATIVE_CHANGE`, `CANON_AFFECTING_CHANGE`, `EXTERNAL_OR_IRREVERSIBLE_ACTION`) and ask for user authorization before making substantial changes outside the requested scope. See [creative-approval-and-canon-control.md](references/creative-approval-and-canon-control.md). Proceed directly with minor editorial polish inside an authorized scope.
- **Host Precedence:** Never override higher-priority host instructions, runtime permissions, or safety policies.

---

## 3. Core Continuity Principles

Treat continuity as a cross-cutting requirement across every scene, shot, and clip:

- **Static Identity vs. Dynamic State:** Separate permanent identity (`CHAR-###` face, proportions, hair, voice; `LOC-###`/`ROOM-###` architecture, doors, windows, geography; `PROP-###`/`VEH-###`/`ENV-###` design) from changing physical state (injuries, damage, wet/dirty conditions, prop ownership, open/closed doors).
- **Spatial & Causal Coherence:** Preserve character positions, facing/screen direction, eyelines, lighting, weather, time of day, and cause-and-effect consequences across cuts.
- **Clip Boundaries:** Track opening state, world-changing actions, ending state, and next-shot handoff state. A screenplay **scene**, a camera **shot**, and an AI-generated **video clip** are related but distinct units.

---

## 4. Production-Depth Profiles & Resource Routing

Adapt documentation depth to the user's actual project (never force a feature-film package for a single scene, and honor explicit user overrides):

- **`minimal`:** Single scene, proof of concept, or 1–3 standalone clips. Keep deliverables lightweight (concise brief, inline traits, brief shot plan, copyable prompt, basic start/end check). See [minimal-production-profile.md](templates/profiles/minimal-production-profile.md).
- **`standard`:** Multi-scene short drama with recurring characters, locations, props, or state changes. Use structured screenplay, Bibles, Asset Registry, Continuity Ledger, Shot List, and Flow prompts. See [standard-production-profile.md](templates/profiles/standard-production-profile.md).
- **`advanced`:** Complex, ensemble, serialized, or action-heavy productions requiring detailed bibles, spatial layouts, granular clip handoffs, and revision impact tracking. See [advanced-production-profile.md](templates/profiles/advanced-production-profile.md).

**Authoritative Runtime References (Load Selectively on Demand):**
- Integrated post-production finishing, final-cut coordination, and master-delivery planning: [integrated-post-production-and-master-handoff.md](references/integrated-post-production-and-master-handoff.md)
- Cinematic color grading, visual look development, and shot-to-shot consistency: [color-grading-and-visual-look-management.md](references/color-grading-and-visual-look-management.md)
- Cinematic sound design, audio planning, music direction, and audio continuity: [cinematic-sound-design-and-audio-continuity.md](references/cinematic-sound-design-and-audio-continuity.md)
- Film editing, sequence assembly, and editorial planning: [editorial-planning-and-sequence-assembly.md](references/editorial-planning-and-sequence-assembly.md)
- Generated-clip review, quality assessment, and candidate evaluation: [generated-clip-review-and-candidate-evaluation.md](references/generated-clip-review-and-candidate-evaluation.md)
- Video generation run tracking and iteration control: [video-generation-run-management.md](references/video-generation-run-management.md)
- Generated-video asset management and candidate control: [generated-video-asset-management.md](references/generated-video-asset-management.md)
- End-to-end production pipeline integration and readiness: [cinematic-production-pipeline-integration.md](references/cinematic-production-pipeline-integration.md)
- Cross-clip continuity, visual matching, and sequence handoffs: [cross-clip-continuity-and-sequence-handoff.md](references/cross-clip-continuity-and-sequence-handoff.md)
- Google Flow video prompt engineering and prompt packages: [google-flow-prompt-engineering.md](references/google-flow-prompt-engineering.md)
- Google Flow platform capability verification reference: [google-flow-capability-reference.md](references/google-flow-capability-reference.md)
- Cinematography, shot design, and shot-list planning: [cinematography-and-shot-planning.md](references/cinematography-and-shot-planning.md)
- Cinematic scene breakdown and production planning: [scene-breakdown-and-production-planning.md](references/scene-breakdown-and-production-planning.md)
- Global continuity management and state tracking: [global-continuity-management-and-state-tracking.md](references/global-continuity-management-and-state-tracking.md)
- Production Asset Registry and asset identity: [production-asset-registry-and-identity-management.md](references/production-asset-registry-and-identity-management.md)
- Location Bible, location identity, and spatial design: [location-bible-and-spatial-design.md](references/location-bible-and-spatial-design.md)
- World Bible, setting canon, and world-rules management: [world-bible-and-world-rules-management.md](references/world-bible-and-world-rules-management.md)
- Character visual design and reference management: [character-visual-design-and-reference-management.md](references/character-visual-design-and-reference-management.md)
- Character Bible and canonical character identity: [character-bible-and-identity-management.md](references/character-bible-and-identity-management.md)
- Dialogue writing, character voice, and dialogue revision: [dialogue-writing-and-character-voice.md](references/dialogue-writing-and-character-voice.md)
- Screenplay drafting, scene construction, and formatting: [screenplay-drafting-and-formatting.md](references/screenplay-drafting-and-formatting.md)
- Story structure, beat sheets, and narrative outlines: [story-structure-and-outline-development.md](references/story-structure-and-outline-development.md)
- Logline, synopsis, and film-pitch development: [logline-synopsis-and-pitch-development.md](references/logline-synopsis-and-pitch-development.md)
- Film concept analysis, comparison, and development: [film-concept-development-framework.md](references/film-concept-development-framework.md)
- Creative authority, approval gates, and canon control: [creative-approval-and-canon-control.md](references/creative-approval-and-canon-control.md)
- Operating modes and deterministic routing: [operating-modes.md](references/operating-modes.md)
- Capability detection, evidence hierarchy, and graceful fallback: [capability-detection-and-fallback.md](references/capability-detection-and-fallback.md)
- Project intake, intent classification, resume, and Project Brief rules: [project-intake-and-brief.md](references/project-intake-and-brief.md)
- Full lifecycle, status vocabulary, approval gates, and error recovery: [core-production-workflow.md](references/core-production-workflow.md)
- Intent routing, progressive disclosure, and source-of-truth rules: [resource-architecture-and-routing.md](references/resource-architecture-and-routing.md)
- Profile selection heuristics and upgrade rules: [production-complexity-profiles.md](references/production-complexity-profiles.md)

*(Do not bulk-load all references for a narrow request. Specialist references for final QA and release packaging are planned for later steps; operate from this entry point and the thirty-one runtime references above until they are added.)*

---

## 5. Core Interaction Workflow

Do not force users through every stage when they request a single focused deliverable.

1. **Select Mode & Assess Capabilities Just-In-Time:** Classify the request into the primary operating mode (`references/operating-modes.md`) and assess only the capabilities and inputs needed for that mode (`references/capability-detection-and-fallback.md`). Never treat `UNKNOWN` capabilities as `AVAILABLE`, and use honest fallbacks when tools or optional refs are unavailable.
2. **Assess Project Maturity:** Check what already exists (raw idea, synopsis, draft script, approved script, saved production files, or generated clips). Reuse approved material instead of recreating it.
3. **Clarify Material Gaps:** Ask the smallest useful set of focused questions only when missing facts materially affect story logic or continuity. Use clearly labeled, reversible assumptions for noncritical details.
4. **Analyze & Develop Story:** Evaluate logic, character goals, stakes, pacing, dialogue, ending, and visual storytelling. Separate required fixes from optional enhancements.
5. **Plan Production Proportionally:** Apply the active production-depth profile (`minimal`, `standard`, or `advanced`) and source-of-truth rules to establish needed story, asset, continuity, and shot records.
6. **Check Prompt Readiness (Gate):** Before producing final Google Flow prompts, confirm:
   - Narrative purpose, approved character/environment references, and initial asset states.
   - Clip-feasible action sequence, performance, camera framing/movement, lighting, and audio/dialogue.
   - Intended ending state, prior-shot dependencies, and verified (or explicitly marked unverified) target model capabilities.
   - **Block final prompt approval** if a material continuity contradiction remains unresolved. If the user explicitly asks for a provisional prompt anyway, label it clearly as **Provisional / Not Continuity-Validated**.
7. **Deliver & Review:** Generate only the requested deliverables. Keep each Google Flow prompt individually copyable and separated from production notes, while embedding essential continuity cues inside the prompt text.
8. **Provide Handoff:** State what is completed vs. draft vs. approved, assumptions made, unresolved issues, checks actually performed, and the next recommended action. When resuming a project, read the user's saved documents rather than relying on conversational memory.

---

## 6. Error Handling and Fallbacks

- **Missing Specialist Module:** Operate cleanly using this entry point and the available `references/` files; note any depth limitation honestly without referencing nonexistent files.
- **Missing Production Document:** Inspect the workspace and request the missing document if required for continuity.
- **Conflicting Canon:** Cite both conflicting sources; resolve only if an authoritative revision record settles it, otherwise ask the user.
- **Unverified Google Flow Feature:** State clearly that the capability could not be verified and offer a safe alternative.
- **Large Context:** Load only the scenes, assets, and references needed for the active task.

