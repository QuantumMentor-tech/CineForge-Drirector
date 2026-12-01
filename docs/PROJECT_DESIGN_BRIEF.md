# Project Design Brief: CineForge Director

**Status:** Step 1 Foundation Draft (Awaiting User Review)  
**Provisional Skill Name:** CineForge Director (`cineforge-director`)  
**Document Date:** 2026-11-30  

---

## 1. Project Name and Purpose

- **Project Name:** CineForge Director `[USER REQUIREMENT]`
- **Purpose:** A reusable, modular AI-agent skill that guides an AI agent in transforming a user's short-drama, film, or movie idea—or an existing/partial script—into a professionally developed screenplay, proportional production bible, reusable asset definitions, global continuity records, scene breakdowns, shot lists, and individually copyable Google Flow video-generation prompts. `[USER REQUIREMENT]`
- **Design Philosophy:** Act as a disciplined film-production workflow system that separates creative canon from recommendations, enforces state and spatial-temporal continuity across clips, adapts documentation depth to project scale, and remains honest about model/platform capabilities. `[USER REQUIREMENT]`

---

## 2. Target Users and Primary Workflows

### Target Users
1. **Solo AI Filmmakers & Short-Drama Creators** `[INFERENCE]` — Users turning raw story ideas into coherent multi-shot Google Flow sequences.
2. **Screenwriters & Pre-Visualization Artists** `[INFERENCE]` — Users bringing partial or complete scripts who need shot planning, asset bibles, and AI video prompts.
3. **Episodic / Multi-Scene Producers** `[INFERENCE]` — Users managing recurring characters, locations, props, and state changes across multiple sessions using portable project files.

### Primary Workflows
1. **Raw Idea → Full Pre-Production & Prompts:** Intake concept → Creative & story diagnostics → Screenplay development → Proportional production bible & asset IDs → Continuity ledger → Shot list → Google Flow prompts → QC review. `[USER REQUIREMENT]`
2. **Existing / Partial Script → Shot & Continuity Pipeline:** Intake supplied script → Identify existing vs. missing elements → Propose substantive edits separately from approved canon → Build asset registry, continuity ledger, shot plan, and Flow prompts. `[USER REQUIREMENT]`
3. **Multi-Session Continuation:** Intake user-saved production documents from a prior session → Reconstruct current canon and continuity state without relying on hidden conversational memory → Continue next production task. `[USER REQUIREMENT]`

---

## 3. Functional Requirements (Baseline R1–R14)

All 14 baseline requirements are preserved as `[USER REQUIREMENT]`:

| ID | Requirement | Summary |
| :--- | :--- | :--- |
| **R1** | Idea-to-film workflow | Accept raw ideas, incomplete concepts, existing screenplays, or developed scripts; determine what already exists and identify the next useful production task. |
| **R2** | Professional directing & creative development | Analyze story logic, originality, character motivation, pacing, stakes, dramatic tension, emotional impact, genre, tone, and ending quality. |
| **R3** | Script creation and editing | Support creating original screenplays and editing supplied scripts; preserve approved creative decisions and identify substantive proposed changes before treating them as final. |
| **R4** | Character consistency | Maintain approved character identities, facial attributes, proportions, hairstyles, costumes, distinctive features, accessories, voice characteristics, and authorized appearance changes. |
| **R5** | World and location consistency | Maintain coherent architecture, room layouts, doors, windows, streets, geography, furniture, recurring props, vehicles, environmental conditions, lighting, and visual style. |
| **R6** | Global asset tracking | Use stable identifiers (`CHAR-001`, `LOC-001`, `ROOM-001`, `PROP-001`, `VEH-001`, `ENV-001` where useful). Track permanent identity separately from changing physical state; record ownership, position, first appearance, condition, dependencies, and authorized changes. |
| **R7** | Continuity ledger | For each relevant shot/clip, define opening state, world-changing actions, ending state, and handoff state. Preserve chronology, spatial relationships, screen direction, eyelines, cause and effect, object ownership, injuries, damage, and environmental changes. |
| **R8** | Cinematography and shot planning | Design shot sizes, camera angles, camera movements, composition, performance direction, lighting, color grading, transitions, and sound for narrative purpose. Avoid actions too complex for the chosen clip duration. |
| **R9** | Google Flow prompt generation | Create individually copyable prompts for planned shots including relevant assets, starting conditions, action sequence, performance, environment, camera direction, lighting, audio (where relevant), ending conditions, and continuity constraints. |
| **R10** | Current capability awareness | Do not hardcode assumptions that every Google Flow model supports identical reference inputs, audio behavior, clip durations, editing modes, or continuity controls; verify against current official documentation when necessary. |
| **R11** | Production quality control | Review scripts, production documents, asset definitions, shot descriptions, and prompts for contradictions before presenting them as approved final deliverables. |
| **R12** | Reusable project documents | Generate production documents that users can save, revise, and re-supply in later conversations; do not rely on hidden or guaranteed cross-session conversational memory. |
| **R13** | Creative ownership | Distinguish approved canon from recommendations, assumptions, and unresolved decisions. Ask focused questions only when missing details materially affect story or production; do not silently invent consequential plot information. |
| **R14** | Scope proportionality | Adapt the number and depth of production documents to project scale (a small scene must not trigger a full feature-film documentation package). |

---

## 4. Non-Goals

The following are explicitly out of scope for the initial CineForge Director skill package:

- **Not a video generator or editor:** The skill produces structured production documents and copyable prompts; it does not render video files or replace a NLE/video editor. `[USER REQUIREMENT]`
- **Not a standalone SaaS, web app, CLI, or database product:** No unapproved Python/JS runtime, database, MCP server, paid API integration, or GUI is included in the baseline architecture. `[USER REQUIREMENT]`
- **Not an automated browser/API bot for Google Flow:** Prompts are generated for the user to copy and use in Google Flow, not submitted automatically via unauthorized scraping or undocumented endpoints. `[INFERENCE]`
- **Not a guarantee of zero AI visual drift:** Instructions and continuity ledgers reduce continuity errors through reference reuse, explicit state tracking, prompt validation, output inspection, and corrective iteration, but cannot guarantee perfect generative output by themselves. `[USER REQUIREMENT]`

---

## 5. Approved Constraints & Provisional Assumptions

### Approved Constraints
- **Evidence & Honesty Discipline:** Every claim must be tagged/distinguished across user requirements, source observations, external facts, inferences, recommendations, assumptions, and unverified items. `[USER REQUIREMENT]`
- **Zero Unapproved Runtime Dependencies:** Initial deliverable is a file-based skill package. Executable utilities may only be proposed later if justified by a specific repeatable need. `[USER REQUIREMENT]`
- **No Hidden Memory Reliance:** All project state must be externalized into user-readable/editable documents. `[USER REQUIREMENT]`

### Provisional Assumptions
- **Target Agent Host:** `[ASSUMPTION]` The skill will follow standard Markdown-based `SKILL.md` + `references/` conventions compatible with Antigravity / agent-skill hosts. (Exact target host compatibility list awaits user confirmation.)
- **Project Document Format:** `[ASSUMPTION]` Markdown (`.md`) with structured tables/YAML-like frontmatter blocks is the default format for user-facing production documents, balancing human readability and AI parseability.
- **Language:** `[ASSUMPTION]` English is the default authoring language for the skill and templates, while generated screenplays/prompts may adapt to the user's requested language.

---

## 6. Expected Inputs and Outputs

### Expected Inputs
- Raw logline, premise, or voice-note-style idea. `[USER REQUIREMENT]`
- Partial outline, beat sheet, character notes, or world notes. `[USER REQUIREMENT]`
- Complete or partial screenplay/script for review, editing, or breakdown. `[USER REQUIREMENT]`
- Previously exported CineForge Director production documents (Asset Registry, Continuity Ledger, Production Bible) for continuation. `[USER REQUIREMENT]`

### Expected Outputs (Scaled by R14 Scope Proportionality)
- **Diagnostic / Intake Summary:** Current project state, missing decisions, and recommended next step.
- **Creative & Script Package:** Story analysis notes, beat sheet/treatment, and screenplay (with proposed edits clearly separated from canon).
- **Production Bible & Asset Registry:** Proportional character, location, room, prop, vehicle, and environment definitions using stable IDs (`CHAR-###`, `LOC-###`, etc.).
- **Global Continuity Ledger:** Shot-by-shot opening, action, ending, and handoff state records.
- **Scene Breakdown & Shot List:** Cinematography, blocking, audio, and duration-feasible shot plans.
- **Google Flow Prompt Library:** Individually copyable, self-contained shot prompts with asset/reference notes and continuity constraints.
- **QC Report:** Pre-delivery contradiction and feasibility check results.

---

## 7. Creative Approval Boundaries

1. **Canon vs. Proposal Separation:** Approved user decisions are locked as **Canon**. Any AI-suggested plot twists, character changes, or script rewrites must be labeled as **Proposed Changes** until the user approves them. `[USER REQUIREMENT]`
2. **Focused Clarification:** Ask targeted questions only when an ambiguity materially impacts story logic, visual continuity, or shot planning. `[USER REQUIREMENT]`
3. **No Silent Invention:** Never silently invent consequential plot events, character backstories, or ending resolutions when the user has not authorized them. `[USER REQUIREMENT]`

---

## 8. Continuity-Management Requirements

- **Identity vs. State Separation (R6):** Permanent attributes (e.g., facial structure, eye color, room architecture, permanent scars) are stored in the Asset Registry; transient states (e.g., wet clothes, broken glass, bloodstain, prop held in left hand, door open/closed) are tracked in the Continuity Ledger. `[USER REQUIREMENT]`
- **Shot Handoff Chain (R7):** Every shot entry records:
  - `Opening State` (inherited from prior shot's handoff or scene start)
  - `World-Changing Actions` (physical, spatial, ownership, or emotional shifts)
  - `Ending State`
  - `Handoff State` (explicit constraints for the next shot)
- **Visual & Spatial Axes:** Preserve screen direction, 180-degree rule/eyelines, lighting direction, weather/time-of-day progression, and cause-and-effect damage/injuries. `[USER REQUIREMENT]`

---

## 9. Google Flow Integration Assumptions

Based on web verification conducted on `2026-11-30` against Google Flow / Veo public documentation (`labs.google`, `blog.google`, `deepmind.google`, `google.com`):

- **Ecosystem Structure:** `[EXTERNAL FACT]` Google Flow integrates Veo video models (e.g., Veo 3 / 3.1 variants), Imagen/image generation for visual assets, and Scene Builder / Flow Agent workflows. *(Verified 2026-11-30)*
- **Core Workflows:** `[EXTERNAL FACT]` Publicly documented workflows include **Ingredients to Video** (reusable character/object/style reference assets), **Frames to Video** (start/end frame anchoring), **Video Extension**, **Camera Controls**, **Scene Builder**, and **Native Synchronized Audio** on supported Veo 3/3.1 models. *(Verified 2026-11-30)*
- **Clip Duration & Model Variance:** `[EXTERNAL FACT]` Standard Veo generations typically output short clips (e.g., 4–8 seconds per block), with resolutions/features varying by model tier (e.g., Veo 3.1 vs. Fast/Lite). *(Verified 2026-11-30)*
- **Volatility & Verification Rule (R10):** `[USER REQUIREMENT]` Exact ingredient slot limits, supported aspect ratios, maximum clip durations, audio-generation rules per mode, and editing controls change across model updates and UI releases. Therefore, `[NEEDS VERIFICATION]` markers must be applied whenever model-specific limits are referenced, and prompts must avoid hardcoding unverified model constraints.

---

## 10. Success Criteria

Step 1 is successful when the planning baseline is complete and verified. For the overall CineForge Director skill (across the 42-step roadmap):
1. An agent using the skill can onboard any user input (raw idea to full script) without losing approved canon (R1, R3, R13).
2. Output depth scales cleanly across micro-scenes, short films, and multi-scene/feature projects (R14).
3. Asset IDs and continuity handoffs catch spatial, temporal, and prop contradictions before prompt delivery (R4–R7, R11).
4. Google Flow prompts are self-contained, copyable, duration-realistic, and capability-aware (R8–R10).
5. All state persists in user-portable documents (R12).

---

## 11. Unresolved Questions (Impact on Later Implementation)

| # | Question | Impact | Target Resolution |
| :--- | :--- | :--- | :--- |
| **Q1** | Which exact AI agent platforms/hosts must be supported (e.g., Antigravity only, or also Claude Code / Cursor / generic Markdown)? | Affects `SKILL.md` frontmatter, packaging metadata, and installation instructions (Steps 6, 38–40). | Before Step 6 |
| **Q2** | Should project state documents be purely Markdown tables/sections, or include optional YAML/JSON blocks for stricter machine parsing? | Affects template design and continuity ledger schemas (Steps 16–26). | Step 4–5 / before Step 16 |
| **Q3** | Are lightweight, zero-dependency validation scripts (e.g., checking broken `CHAR-###` IDs or missing handoffs) desired in Phase 7, or should the skill remain 100% prompt/document-only? | Affects Phase 7 QA tooling scope (Steps 33–37). | Before Step 33 |
| **Q4** | Which specific Google Flow model tier(s) (e.g., Veo 3.1 Standard vs. Fast, Ingredients vs. Frames) should serve as the default prompt profile when the user does not specify one? | Affects default prompt templates and duration guidance (Steps 27–32). | Before Step 27 |
| **Q5** | Should the workspace be initialized as a Git repository now so each roadmap step has a clean commit checkpoint? | Affects version control and rollback safety across Steps 2–42. | Before Step 2 |

