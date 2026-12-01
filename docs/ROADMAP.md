# Implementation Roadmap: CineForge Director (42 Steps)

**Status:** Step 1 Complete (Awaiting User Approval to Proceed to Step 2)  
**Scope Rule:** Steps 2–42 are planned only and are **NOT** authorized to execute until explicitly instructed by the user.  

---

## Phase 1: Requirements and Architecture (Steps 1–5)

### Step 1: Project Audit, Requirements Baseline, and Architecture Foundation *(Current Step)*
- **Objective:** Audit workspace and source materials, consolidate R1–R14, identify unresolved decisions, and establish the Step 1 planning documents.
- **Dependencies:** None.
- **Major Deliverable:** `docs/PROJECT_DESIGN_BRIEF.md`, `docs/ARCHITECTURE_DECISIONS.md`, `docs/ROADMAP.md`.
- **Completion Condition:** All three planning docs verified at their repository paths with Step 1 validation report completed.

### Step 2: Git Checkpoint and Source-Document Reconciliation
- **Objective:** Initialize Git (if approved) and reconcile any newly supplied reference documents against Step 1 assumptions.
- **Dependencies:** Step 1 approval.
- **Major Deliverable:** Clean Git baseline and updated `docs/ARCHITECTURE_DECISIONS.md` (if new sources are provided).
- **Completion Condition:** Repository checkpointed and open questions Q1–Q5 resolved or formally deferred.

### Step 3: Canonical Data Schema and ID Specification
- **Objective:** Define exact schemas for `CHAR-###`, `LOC-###`, `ROOM-###`, `PROP-###`, `VEH-###`, `ENV-###`, and shot handoff records.
- **Dependencies:** Step 2.
- **Major Deliverable:** Schema specification section in `docs/ARCHITECTURE_DECISIONS.md` (or dedicated schema spec).
- **Completion Condition:** Every R6 and R7 field has a defined format, required/optional status, and example.

### Step 4: Scope-Proportionality Tier Matrix (R14)
- **Objective:** Define exact triggers and document sets for Micro-Scene (Tier S), Short Film (Tier M), and Feature/Episodic (Tier L) projects.
- **Dependencies:** Step 3.
- **Major Deliverable:** Proportionality matrix and routing ruleset.
- **Completion Condition:** Clear, unambiguous rules prevent over-documenting small scenes or under-documenting complex films.

### Step 5: Architecture Sign-Off and Skeleton Scaffolding
- **Objective:** Create empty/stub directory structure for `references/`, `templates/`, `examples/`, and `tests/` per approved design.
- **Dependencies:** Steps 2–4.
- **Major Deliverable:** Verified repository folder skeleton.
- **Completion Condition:** Directory tree matches `docs/ARCHITECTURE_DECISIONS.md` with no stray files.

---

## Phase 2: Core Skill and Interaction (Steps 6–10)

### Step 6: `SKILL.md` Frontmatter, Activation Triggers, and Role Definition
- **Objective:** Author `SKILL.md` metadata, activation criteria, persona, and top-level workflow overview.
- **Dependencies:** Step 5.
- **Major Deliverable:** Initial `SKILL.md` header and activation section.
- **Completion Condition:** Activation triggers accurately cover idea-to-film, script-to-prompts, and continuation workflows.

### Step 7: Intake and Existing-Asset Detection (`01-intake-and-scope.md`)
- **Objective:** Build the intake module that classifies user inputs (raw idea, partial notes, script, or saved CineForge docs) and selects the next task.
- **Dependencies:** Steps 4, 6.
- **Major Deliverable:** `references/01-intake-and-scope.md`.
- **Completion Condition:** Module deterministically routes all four R1 input types and applies R14 tiering.

### Step 8: Creative Ownership and Questioning Protocol
- **Objective:** Codify R13 rules distinguishing Canon, Proposed Changes, Assumptions, and Unresolved Decisions, plus focused questioning limits.
- **Dependencies:** Step 7.
- **Major Deliverable:** Ownership & questioning ruleset in `SKILL.md` and `references/01-intake-and-scope.md`.
- **Completion Condition:** Agent never silently invents consequential plot details and groups clarifying questions concisely.

### Step 9: Cross-Session Document Persistence Protocol (R12)
- **Objective:** Define how the agent instructs users to save, name, version, and re-supply project documents across separate conversations.
- **Dependencies:** Step 7.
- **Major Deliverable:** `templates/project-overview.md` and persistence instructions in `SKILL.md`.
- **Completion Condition:** A cold-start session can resume a project solely from exported Markdown files.

### Step 10: Core Skill Routing Verification
- **Objective:** Dry-run the core `SKILL.md` + `01-intake-and-scope.md` routing logic against sample user prompts.
- **Dependencies:** Steps 6–9.
- **Major Deliverable:** Routing walkthrough log.
- **Completion Condition:** All intake paths route to the right reference module without circular or missing transitions.

---

## Phase 3: Concept and Screenwriting (Steps 11–15)

### Step 11: Directing Critique and Story Diagnostics (`02-story-and-script.md` Part A)
- **Objective:** Implement R2 diagnostic frameworks for story logic, originality, motivation, pacing, stakes, tension, emotion, genre, tone, and ending quality.
- **Dependencies:** Step 10.
- **Major Deliverable:** Story critique framework in `references/02-story-and-script.md`.
- **Completion Condition:** Critique covers all 10 R2 dimensions with actionable, non-prescriptive recommendations.

### Step 12: Original Screenplay Development Workflow
- **Objective:** Define the progression from premise/logline → beat sheet/treatment → properly formatted screenplay.
- **Dependencies:** Step 11.
- **Major Deliverable:** Original screenplay workflow in `references/02-story-and-script.md`.
- **Completion Condition:** Workflow supports both rapid short-drama beats and full multi-scene scripts.

### Step 13: Supplied Script Editing and Diff-Proposal Protocol (R3)
- **Objective:** Define how to edit user-supplied scripts while preserving approved lines/beats and isolating substantive proposed changes.
- **Dependencies:** Step 11.
- **Major Deliverable:** Script-editing rules and `templates/screenplay-template.md`.
- **Completion Condition:** Substantive edits are presented as reviewable proposals rather than silently overwritten canon.

### Step 14: Beat-to-Scene Segmentation Rules
- **Objective:** Establish how scenes are numbered, titled, and linked to story beats and visual locations.
- **Dependencies:** Steps 12–13.
- **Major Deliverable:** Scene-numbering and header conventions in `references/02-story-and-script.md`.
- **Completion Condition:** Every scene has a unique ID, location link, time-of-day tag, and dramatic objective.

### Step 15: Phase 3 Screenwriting Dry-Run
- **Objective:** Validate story critique and script editing rules against a sample raw idea and a sample flawed script.
- **Dependencies:** Steps 11–14.
- **Major Deliverable:** Phase 3 verification notes.
- **Completion Condition:** Canon preservation and R2 diagnostic coverage pass manual review.

---

## Phase 4: Production Bible and Asset Design (Steps 16–21)

### Step 16: Character Identity and Consistency System (`03-world-and-assets.md` Part A)
- **Objective:** Define R4 character sheets covering facial attributes, proportions, hair, costume, distinctive features, accessories, voice, and authorized changes.
- **Dependencies:** Step 3, Step 14.
- **Major Deliverable:** Character specification in `references/03-world-and-assets.md`.
- **Completion Condition:** Character template captures all R4 attributes in prompt-ready language.

### Step 17: World, Architecture, and Location System (`03-world-and-assets.md` Part B)
- **Objective:** Define R5 location/room specs covering floorplans/layouts, doors, windows, streets, geography, furniture, lighting, and visual style.
- **Dependencies:** Step 16.
- **Major Deliverable:** Location/room specification in `references/03-world-and-assets.md`.
- **Completion Condition:** Locations prevent impossible spatial jumps or vanishing doors/windows.

### Step 18: Props, Vehicles, and Environment Asset Rules (`03-world-and-assets.md` Part C)
- **Objective:** Define `PROP-###`, `VEH-###`, and `ENV-###` tracking including ownership, position, first appearance, condition, and dependencies.
- **Dependencies:** Step 17.
- **Major Deliverable:** Complete `references/03-world-and-assets.md`.
- **Completion Condition:** All six R6 asset prefixes are fully specified with dependency tracking.

### Step 19: Portable Asset Registry Template
- **Objective:** Build `templates/asset-registry.md` separating permanent identity blocks from dynamic state summaries.
- **Dependencies:** Step 18.
- **Major Deliverable:** `templates/asset-registry.md`.
- **Completion Condition:** Template scales cleanly for Tier S, M, and L projects.

### Step 20: Visual Style and Reference-Image Guidance
- **Objective:** Define how visual style guides and "Ingredient" reference descriptions are structured for consistent downstream AI generation.
- **Dependencies:** Step 19.
- **Major Deliverable:** Visual style & reference-asset section in `references/03-world-and-assets.md`.
- **Completion Condition:** Character/prop descriptions translate directly into reusable image/ingredient references.

### Step 21: Phase 4 Asset Registry Verification
- **Objective:** Test the Asset Registry template on a multi-character, multi-prop scene with an authorized costume/condition change.
- **Dependencies:** Steps 16–20.
- **Major Deliverable:** Phase 4 verification notes.
- **Completion Condition:** Permanent identity remains locked while authorized state change is cleanly logged.

---

## Phase 5: Global Continuity System (Steps 22–26)

### Step 22: Shot-Level State Transition Model (`04-continuity-ledger.md` Part A)
- **Objective:** Formalize the R7 four-part state model: Opening State, World-Changing Actions, Ending State, and Handoff State.
- **Dependencies:** Step 21.
- **Major Deliverable:** State transition rules in `references/04-continuity-ledger.md`.
- **Completion Condition:** Every state-mutating action maps cleanly to an Ending and Handoff state.

### Step 23: Spatial, Screen-Direction, and Eyeline Rules (`04-continuity-ledger.md` Part B)
- **Objective:** Codify 180-degree axis rules, camera-relative left/right orientation, eyeline matching, and room-exit/entry vectors.
- **Dependencies:** Step 22.
- **Major Deliverable:** Spatial continuity rules in `references/04-continuity-ledger.md`.
- **Completion Condition:** Rules catch reversed screen direction and mismatched eyelines across adjacent shots.

### Step 24: Temporal, Causality, Injury, Damage, and Ownership Rules
- **Objective:** Codify persistence of physical damage, injuries, wet/dirty states, time-of-day/lighting shifts, and object handoffs between characters.
- **Dependencies:** Step 23.
- **Major Deliverable:** Complete `references/04-continuity-ledger.md`.
- **Completion Condition:** Causality rules enforce that damage/ownership persists until explicitly repaired/transferred.

### Step 25: Continuity Ledger Template
- **Objective:** Create `templates/continuity-ledger.md` with clear, scannable shot-by-shot handoff rows/blocks.
- **Dependencies:** Step 24.
- **Major Deliverable:** `templates/continuity-ledger.md`.
- **Completion Condition:** Template links every shot to Asset IDs and previous/next shot handoffs.

### Step 26: Phase 5 Continuity Stress-Test
- **Objective:** Walk through a complex action/prop-transfer sequence to verify the ledger catches intentional continuity traps.
- **Dependencies:** Steps 22–25.
- **Major Deliverable:** Phase 5 stress-test log.
- **Completion Condition:** Ledger rules detect all planted spatial, ownership, and injury contradictions.

---

## Phase 6: Scene, Shot, and Google Flow Prompt Production (Steps 27–32)

### Step 27: Cinematography and Shot-Planning Guide (`05-cinematography-and-shots.md`)
- **Objective:** Define shot sizes, angles, camera movements, composition, performance, lighting, color grading, transitions, and sound design rules (R8).
- **Dependencies:** Step 26.
- **Major Deliverable:** `references/05-cinematography-and-shots.md`.
- **Completion Condition:** Every cinematography choice ties explicitly to narrative purpose.

### Step 28: Clip-Duration Feasibility and Action-Pacing Rules
- **Objective:** Define action-budget guidelines so planned shots fit cleanly within short generative clip durations (e.g., 4–8s) without overcrowding.
- **Dependencies:** Step 27.
- **Major Deliverable:** Duration-feasibility rubric in `references/05-cinematography-and-shots.md` and `templates/shot-list.md`.
- **Completion Condition:** Overly complex multi-beat actions are automatically split into sequential shots.

### Step 29: Google Flow Capability-Awareness Protocol (`06-google-flow-prompting.md` Part A)
- **Objective:** Codify R10 rules for verifying current Google Flow / Veo features (Ingredients, Frames, Extension, Audio, Durations) without hardcoding stale assumptions.
- **Dependencies:** Step 28.
- **Major Deliverable:** Capability-verification protocol in `references/06-google-flow-prompting.md`.
- **Completion Condition:** Prompting module explicitly separates verified capabilities from `[NEEDS VERIFICATION]` model-dependent traits.

### Step 30: Google Flow Prompt Anatomy and Assembly (`06-google-flow-prompting.md` Part B)
- **Objective:** Define the R9 per-shot prompt structure (assets, starting state, action, performance, environment, camera, lighting, audio, ending state, continuity constraints).
- **Dependencies:** Step 29.
- **Major Deliverable:** Complete `references/06-google-flow-prompting.md`.
- **Completion Condition:** Prompts are self-contained, unambiguous, and avoid conflicting style/camera cues.

### Step 31: Shot List and Copyable Flow Prompt Library Templates
- **Objective:** Create `templates/shot-list.md` and `templates/flow-prompt-library.md` with clean, individually copyable prompt blocks.
- **Dependencies:** Step 30.
- **Major Deliverable:** `templates/shot-list.md`, `templates/flow-prompt-library.md`.
- **Completion Condition:** Each shot prompt can be copied in one action with attached asset/reference checklist.

### Step 32: Phase 6 End-to-End Prompt Generation Dry-Run
- **Objective:** Generate a complete shot list and Flow prompt library from the Step 26 test sequence.
- **Dependencies:** Steps 27–31.
- **Major Deliverable:** Phase 6 dry-run artifact.
- **Completion Condition:** Every prompt includes opening/ending continuity constraints and feasible clip pacing.

---

## Phase 7: Quality Assurance and Evaluation (Steps 33–37)

### Step 33: Production Quality-Control Playbook (`07-quality-control.md`)
- **Objective:** Codify R11 pre-delivery checks across script, asset registry, continuity ledger, shot list, and Flow prompts.
- **Dependencies:** Step 32.
- **Major Deliverable:** `references/07-quality-control.md`.
- **Completion Condition:** Playbook defines explicit pass/fail checks for contradictions, missing IDs, and duration overloads.

### Step 34: Evaluation Scenarios and Adversarial Test Cases
- **Objective:** Create `tests/test-scenarios.md` covering raw idea, partial script, multi-session resume, micro-scene scaling, and continuity traps.
- **Dependencies:** Step 33.
- **Major Deliverable:** `tests/test-scenarios.md`.
- **Completion Condition:** All 14 baseline requirements (R1–R14) are covered by at least one test scenario.

### Step 35: Output Validation Rubric and Optional Tooling Assessment
- **Objective:** Build `tests/qc-checklist.md` and evaluate whether any deterministic validation helper script is genuinely justified (per Section 6).
- **Dependencies:** Step 34.
- **Major Deliverable:** `tests/qc-checklist.md` and tooling decision record.
- **Completion Condition:** Rubric is repeatable and any tooling recommendation documents cost, benefit, and alternatives.

### Step 36: Reference Examples (Tier S Micro-Scene & Tier M Short Film)
- **Objective:** Author complete worked examples in `examples/micro-scene-example/` and `examples/short-film-example/`.
- **Dependencies:** Step 35.
- **Major Deliverable:** Two complete, QC-verified example packages.
- **Completion Condition:** Examples demonstrate R14 proportionality and pass `tests/qc-checklist.md`.

### Step 37: Full Skill Regression & Contradiction Audit
- **Objective:** Execute the full `tests/test-scenarios.md` suite against the assembled `SKILL.md`, `references/`, and `templates/` and fix any gaps.
- **Dependencies:** Step 36.
- **Major Deliverable:** QA audit report with all defects resolved.
- **Completion Condition:** Zero unresolved critical/high defects across R1–R14.

---

## Phase 8: Documentation, Packaging, and Release (Steps 38–42)

### Step 38: `SKILL.md` Final Polish and Context-Budget Audit
- **Objective:** Trim redundancy in `SKILL.md`, verify relative links to `references/` and `templates/`, and confirm lean context usage.
- **Dependencies:** Step 37.
- **Major Deliverable:** Finalized `SKILL.md`.
- **Completion Condition:** All internal file links resolve and instructions are free of contradictions.

### Step 39: Installation and Multi-Session User Guide (`docs/INSTALLATION.md`)
- **Objective:** Write clear setup, activation, and cross-session document workflow instructions for end users.
- **Dependencies:** Step 38.
- **Major Deliverable:** `docs/INSTALLATION.md`.
- **Completion Condition:** A new user can install the skill and run their first project without guesswork.

### Step 40: Packaging Metadata and Portability Verification
- **Objective:** Verify clean package structure, no stray scratch files, no secrets, and compatibility with target agent host(s).
- **Dependencies:** Step 39.
- **Major Deliverable:** Clean package manifest/checklist verification.
- **Completion Condition:** Package passes portability and cleanliness inspection.

### Step 41: Release Notes and Known-Limitations Documentation (`docs/RELEASE_NOTES.md`)
- **Objective:** Document v1.0.0 capabilities, verified Google Flow baseline date, known limitations, and upgrade path.
- **Dependencies:** Step 40.
- **Major Deliverable:** `docs/RELEASE_NOTES.md`.
- **Completion Condition:** All limitations and `[NEEDS VERIFICATION]` boundaries are transparently documented.

### Step 42: Final Release Gate and Completion Sign-Off
- **Objective:** Run final end-to-end release validation, create release Git tag/checkpoint, and deliver final release summary.
- **Dependencies:** Step 41.
- **Major Deliverable:** Tagged v1.0.0 release and final validation report.
- **Completion Condition:** All 42 steps verified complete with zero unauthorized dependencies or unverified claims.

