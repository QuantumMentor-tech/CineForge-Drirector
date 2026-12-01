# Google Flow Video Prompt Engineering, Prompt Architecture, and Generation-Ready Prompt Packages

## 1. Purpose and Scope Boundary

This reference defines the authoritative framework for converting approved cinematic shot records (`templates/cinematic-shot-record.md`, `templates/film-shot-list.md`) into clean, individually copyable **Google Flow** video-generation prompts and generation-ready prompt packages.

**Central Rule:** The copyable prompt must describe the intended cinematic result in natural language; the surrounding package must preserve the reasoning, references, settings, assumptions, and continuity constraints; and any platform-specific claim must be backed by [google-flow-capability-reference.md](google-flow-capability-reference.md) or labeled `NEEDS_VERIFICATION`.

**Strict Scope Boundary (Step 24):**
- **In scope:** Shot-to-prompt conversion, natural-language prompt architecture, single-shot vs. explicit multi-shot discipline, reference/ingredient & frame-input manifests, continuity-aware prompting, model-neutral vs. mode-aware prompting, 12-dimension quality rubric, failure-guided iteration, and prompt readiness.
- **Out of scope:** Browser automation, undocumented API clients, direct Flow submission, image/video rendering, full cross-clip continuity reconciliation engines, or NLE assembly.

---

## 2. Operating Mode & Cross-Reference Routing

- **Primary Operating Mode:** `VIDEO_PROMPT_AUTHORING` (see [operating-modes.md](operating-modes.md)).
- **Upstream & Peer References (Load Selectively on Demand):**
  - Platform capabilities & verification dates: [google-flow-capability-reference.md](google-flow-capability-reference.md)
  - Cinematography & shot planning: [cinematography-and-shot-planning.md](cinematography-and-shot-planning.md)
  - Scene breakdown & production briefs: [scene-breakdown-and-production-planning.md](scene-breakdown-and-production-planning.md)
  - Character, Location, World, Asset & Continuity canons: [character-bible-and-identity-management.md](character-bible-and-identity-management.md), [character-visual-design-and-reference-management.md](character-visual-design-and-reference-management.md), [location-bible-and-spatial-design.md](location-bible-and-spatial-design.md), [production-asset-registry-and-identity-management.md](production-asset-registry-and-identity-management.md), [global-continuity-management-and-state-tracking.md](global-continuity-management-and-state-tracking.md)
  - Creative approval & capability fallback: [creative-approval-and-canon-control.md](creative-approval-and-canon-control.md), [capability-detection-and-fallback.md](capability-detection-and-fallback.md)

---

## 3. Input Contract & Source Precedence

### 3.1 Required / Primary Inputs
- Parent `SCN-###`, `SHT-###`, approved scene/shot purpose, primary subject(s), primary action, intended environment (`LOC-###`), framing & camera intent, required visual outcome, and material continuity constraints.
- Missing optional inputs (reference images, start/end frames, exact duration, target model) do **not** block a bounded model-neutral draft, provided gaps are labeled `ASSUMPTION` or `NEEDS_VERIFICATION`.

### 3.2 Source Precedence
1. User's current explicit requirements.
2. Approved screenplay & approved creative decisions.
3. Canonical Character, World, Location, and Asset records for their respective domains.
4. Approved Scene Breakdown & Cinematography Shot Plan.
5. Continuity Ledger handoff requirements.
6. Clearly labeled `PROPOSED` / `ASSUMPTION` details.
- Never silently resolve conflicting sources; flag the conflict and stop/escalate before marking `Ready`.

---

## 4. Prompt Construction Framework (Modular Natural Language)

Front-load the highest-priority visual instructions and select only the modules needed for the shot:

1. **Framing, Angle & Camera Behavior:** Translate shot size, angle, composition, and camera movement into direct visual language. Distinguish camera movement from subject movement; never combine contradictory camera commands (e.g., locked-off static + continuous orbit).
2. **Primary Subject & State:** Include only visually relevant canonical traits (`CHAR-###`), current wardrobe (`WARD-###`), injuries, and carried/nearby props (`PROP-###`). Never dump full character biographies into the prompt box.
3. **Action & Performance:** Use observable physical behavior (`start state -> main action -> reaction/result`) rather than abstract inner monologue. Keep action complexity proportionate to clip duration; if too dense, split into sequential `SHT-###` prompts.
4. **Environment & Spatial Context:** Ground key `LOC-###` architecture, portals, sightlines, FG/BG layering, and atmospheric motion without inventing unverified room dimensions.
5. **Lighting, Atmosphere & Visual Style:** Capture motivated light sources, contrast, and approved palette/look. Never invent fake film/cinematographer references as project canon.
6. **Audio & Dialogue (Mode-Dependent):** Preserve exact `APPROVED` dialogue in quotation marks only when audio generation is intended and capability support is verified/noted. Label unverified voice/lip-sync support as `NEEDS_VERIFICATION`.
7. **Selective Negative / Exclusionary Guidance:** Add targeted exclusions only when needed to prevent continuity drift (e.g., concealing an off-screen reveal). Never claim negative instructions guarantee model compliance.

---

## 5. Single-Shot Discipline & Separation of Concerns

- **Default:** One coherent copyable prompt per `SHT-###` (`templates/google-flow-video-prompt.md`).
- **Multi-Shot Requests:** Only combine shots when explicitly requested AND compatible with verified workflow capabilities; otherwise split into separate `SHT-###` prompt records linked in `templates/google-flow-prompt-package.md`.
- **Strict Separation:** Keep the **Copyable Prompt** block completely free of internal IDs (unless verified `@` reference syntax is intentionally used), troubleshooting notes, unverified UI settings, aspect ratios, or checklists. Put all metadata, settings, reference manifests, and assumptions outside the copyable block.

---

## 6. Reference Images, Ingredients, and Frame Inputs

- **Ingredients (Characters, Locations, Props, Styles):** Document in the Reference-Input Manifest (`Reference ID`, `Actual asset/path`, `Role`, `Intended use`, `Required consistency`, `Selection status`: `Available | Supplied | Missing | Unresolved`). Never claim an asset is uploaded or selected merely because its registry ID exists.
- **Start / End Frames:** When `Frames` conditioning is verified/selected, specify opening composition, transition action, and ending composition outside the prompt as frame-input instructions; never claim a text description is an uploaded frame image.
- **Identity vs. State:** Preserve stable `CHAR-###` / `PROP-###` / `LOC-###` identity while encoding shot-specific temporary states (wet coat, cracked screen, dim lighting).

---

## 7. Prompt Readiness, 12-Dimension Rubric & Iteration

### 7.1 Readiness States
- `Ready` (`COMPLETE`): Purpose, action, visual/continuity constraints, and required inputs/capabilities are verified.
- `Ready with assumptions` (`IN_PROGRESS` / `AWAITING_APPROVAL`): Non-blocking `ASSUMPTION` or `NEEDS_VERIFICATION` settings clearly labeled outside the copyable prompt.
- `Awaiting approval` (`AWAITING_APPROVAL`): Material creative interpretation or canon-affecting proposal requires user sign-off.
- `Blocked` (`BLOCKED` / `NEEDS_INPUT`): Contradictory continuity, missing mandatory canon/reference, overloaded action, or unsupported mode conflict.
- **Never** equate a well-written prompt with a verified video generation; generation success can only be confirmed after inspecting an actual rendered clip.

### 7.2 Lightweight 12-Dimension Quality Rubric (`PASS` / `NEEDS_REVIEW` / `BLOCKED`)
Evaluate: (1) Source fidelity, (2) Subject clarity, (3) Action clarity, (4) Visual specificity, (5) Camera coherence, (6) Spatial coherence, (7) Continuity fidelity, (8) Style coherence, (9) Reference readiness, (10) Capability compatibility, (11) Prompt economy, (12) Evaluation clarity. A single `BLOCKED` dimension blocks `Ready` status regardless of other ratings.

### 7.3 Failure-Guided Optimization
When iterating after a weak generation: compare intended vs. observed clip -> diagnose likely cause (subject drift, overloaded action, camera conflict, reference confusion, audio mismatch) -> preserve working instructions -> make the minimal targeted edit -> record revision lineage without claiming the new prompt has been tested.

---

## 8. Nine-Stage Operational Workflow

1. **Classify Request** (single prompt, shot-list batch, revision, mode adaptation, reference package, or audit).
2. **Establish Source Material** (load only active `SHT-###`, `SCN-###`, and referenced canon).
3. **Resolve Material Uncertainty** (ask only for blocking gaps; use labeled assumptions for minor details).
4. **Determine Prompt Strategy** (text-only, ingredients, start/end frames, or multi-shot package).
5. **Compose Copyable Prompt** (clean natural language).
6. **Build Prompt Package** (when multi-shot or full traceability is needed).
7. **Validate** (check against 12-dimension rubric + [google-flow-capability-reference.md](google-flow-capability-reference.md)).
8. **Deliver** (clearly delimited copyable block + concise external metadata).
9. **Stop at Requested Boundary** (do not auto-submit or jump to Step 25+ cross-clip reconciliation).

