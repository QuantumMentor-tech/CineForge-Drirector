# File-Role Matrix: CineForge Director

**Status:** Step 3 Deliverable  
**Last Updated:** 2026-11-30  

---

## 1. Architectural Layer Separation

CineForge Director strictly separates two architectural layers:

- **Layer A — Skill Package (`cineforge-director/`):** Maintained skill instructions, specialist references, routing rules, reusable templates, JSON schemas, fixtures, and documentation. Defines *how the AI agent behaves*.
- **Layer B — Individual Film-Production Workspace (`<film-project>/`):** Project-specific documents generated for a single user film or drama. Defines *one particular fictional world and production*.

> [!IMPORTANT]
> Film-specific story facts, character identities, and continuity states belong exclusively in **Layer B** and must never leak into **Layer A** skill instructions. Files marked `Planned` or `Deferred` do not yet exist in the repository.

---

## 2. Layer A: Skill Package Matrix

### 2.1 Core Entry Point and Metadata

| Path | Layer | Responsibility | Status | Req / Opt | Main Consumer | Load Condition | Inputs | Outputs | Dependencies | Source of Truth | Validation | Roadmap Step |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SKILL.md` | Layer A | Root entry point, metadata, guardrails, workflow router | **Planned** | Required | Agent host runtime | Discovery (frontmatter) & Activation (body) | User request, host context | Routed workflow & specialist loading | `references/skill-entrypoint-standard.md`, `schemas/skill-frontmatter.schema.json` | Skill entry-point behavior | Schema + Structural + Semantic + Link checks | Steps 6, 38 |
| `README.md` | Layer A | Human-facing package overview and quickstart | **Planned** | Optional | Human users / maintainers | Manual reading | Package structure | Overview & links | `docs/PROJECT_DESIGN_BRIEF.md` | Human overview | Link & accuracy check | Step 39 |
| `VERSION` | Layer A | Semantic version string for package releases | **Planned** | Optional | Maintainers / packaging | Release / packaging | Release gate | Version identifier | `CHANGELOG.md` | Current package version | SemVer format check | Steps 40–42 |
| `CHANGELOG.md` | Layer A | Chronological record of package changes | **Planned** | Optional | Maintainers / users | Release / upgrade review | Completed milestones | Release history | `docs/ROADMAP.md` | Change history | Manual review | Steps 41–42 |
| `MANIFEST.json` | Layer A | Package inventory & compatibility metadata | **Deferred** | Optional | Packaging / host tools | Packaging / distribution | Verified file tree | Machine-readable manifest | Existing files only | Package inventory | JSON parse + file-existence check | Step 40 |

### 2.2 Specialist Instructions and References

| Path | Layer | Responsibility | Status | Req / Opt | Main Consumer | Load Condition | Inputs | Outputs | Dependencies | Source of Truth | Validation | Roadmap Step |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `references/skill-entrypoint-standard.md` | Layer A | Root `SKILL.md` authoring & activation standard | **Existing** | Required | Skill authors / QA | Authoring or auditing `SKILL.md` | `agentskills.io` spec, QPIS baseline | Entry-point rules | `references/metadata-validation-contract.md` | Entry-point authoring standard | Spec alignment & link check | Step 2 |
| `references/metadata-validation-contract.md` | Layer A | Five-layer frontmatter & package validation contract | **Existing** | Required | QA / validators | Validating `SKILL.md` metadata | `SKILL.md`, `schemas/skill-frontmatter.schema.json` | `PASS`/`FAIL`/`WARNING` outcomes | `schemas/skill-frontmatter.schema.json`, `tests/fixtures/skill-frontmatter-cases.json` | Validation contract | Fixture & schema check | Step 2 |
| `references/resource-architecture-and-routing.md` | Layer A | Intent routing, progressive disclosure, source-of-truth rules | **Existing** | Required | `SKILL.md` / Agent | Every routing decision | User intent, existing Layer B docs | Minimal reference/template load plan | `docs/FILE_ROLE_MATRIX.md` | Routing & data-ownership invariants | Routing coverage & link check | Step 3 |
| `references/production-complexity-profiles.md` | Layer A | Minimal, Standard, and Advanced film-depth selection rules | **Existing** | Required | Intake / Agent | Project intake or scope change | Project scale, recurring assets, user preference | Selected profile & deliverable list | `templates/profiles/*.md` | Production-depth selection logic | Profile differentiation check | Step 3 |
| `references/01-intake-and-scope.md` | Layer A | Input classification, existing-asset detection, questioning | **Planned** | Required | Agent (on activation) | Start of session or new input | User prompt & supplied files | Intake summary & next-step plan | `references/production-complexity-profiles.md` | Intake & questioning protocol | Scenario walkthrough | Steps 7–8 |
| `references/02-story-and-script.md` | Layer A | Directing critique, concept analysis, screenplay writing & diff-editing | **Planned** | Required | Agent (story/script) | Concept, critique, or script tasks | Premise, notes, or draft script | Diagnostics, beats, screenplay | `references/01-intake-and-scope.md` | Story & screenplay rules | Phase 3 dry-run | Steps 11–14 |
| `references/03-world-and-assets.md` | Layer A | Character, world/location, prop, vehicle, and environment ID design | **Planned** | Required | Agent (bible/assets) | Character, world, or asset tasks | Approved story/script | Asset definitions (`CHAR-###`, `LOC-###`, etc.) | `references/02-story-and-script.md` | Identity vs. state asset rules | Phase 4 verification | Steps 16–20 |
| `references/04-continuity-ledger.md` | Layer A | Opening/action/ending/handoff state, eyelines, causality, damage | **Planned** | Required | Agent (continuity) | Multi-shot planning or continuity repair | Asset Registry, prior clip states | Shot-level continuity ledger | `references/03-world-and-assets.md` | Continuity & state-transition rules | Phase 5 stress-test | Steps 22–24 |
| `references/05-cinematography-and-shots.md` | Layer A | Scene breakdown, shot design, camera, audio, clip-duration feasibility | **Planned** | Required | Agent (shot planning) | Breakdown or shot-list tasks | Approved script, assets, continuity | Scene breakdown & shot list | `references/04-continuity-ledger.md` | Cinematography & pacing rules | Duration-feasibility review | Steps 27–28 |
| `references/06-google-flow-prompting.md` | Layer A | Copyable Google Flow prompt assembly & capability verification | **Planned** | Required | Agent (prompting) | Video-prompt generation or clip revision | Shot list, assets, continuity, Flow docs | Copyable per-shot Flow prompts | `references/05-cinematography-and-shots.md` | Flow prompting & R10 rules | Phase 6 dry-run | Steps 29–30 |
| `references/07-quality-control.md` | Layer A | Pre-delivery contradiction & feasibility audit; post-production guidance | **Planned** | Required | Agent (QC / post) | Before final delivery or post-prod review | All active Layer B deliverables | QC report / revision plan | All `references/01`–`06` | QC & post-production rules | Regression audit | Steps 33, 37 |

### 2.3 Reusable Templates

| Path | Layer | Responsibility | Status | Req / Opt | Main Consumer | Load Condition | Inputs | Outputs | Dependencies | Source of Truth | Validation | Roadmap Step |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `templates/profiles/minimal-production-profile.md` | Layer A | Deliverable checklist & overrides for Minimal profile | **Existing** | Required | Agent / User | Minimal profile selected | User project goal | Scoped deliverable plan | `references/production-complexity-profiles.md` | Minimal profile template | Completeness checklist | Step 3 |
| `templates/profiles/standard-production-profile.md` | Layer A | Deliverable checklist & overrides for Standard profile | **Existing** | Required | Agent / User | Standard profile selected | Multi-scene/recurring-asset project | Scoped deliverable plan | `references/production-complexity-profiles.md` | Standard profile template | Completeness checklist | Step 3 |
| `templates/profiles/advanced-production-profile.md` | Layer A | Deliverable checklist & overrides for Advanced profile | **Existing** | Required | Agent / User | Advanced profile selected | Complex/serialized/ensemble project | Scoped deliverable plan | `references/production-complexity-profiles.md` | Advanced profile template | Completeness checklist | Step 3 |
| `templates/project-overview.md` | Layer A | Portable project brief, canon lock, & session-resume header | **Planned** | Required | Agent / User | Project start or export | User brief & profile | Layer B Project Brief | `references/01-intake-and-scope.md` | Project overview template | Cold-start resume test | Step 9 |
| `templates/screenplay-template.md` | Layer A | Screenplay formatting & proposed-edit diff block | **Planned** | Required | Agent / User | Screenplay creation/edit | Story beats or draft | Layer B Screenplay | `references/02-story-and-script.md` | Screenplay template | Format & diff check | Step 13 |
| `templates/production-bible.md` | Layer A | Unified visual style, tone, and production-bible structure | **Planned** | Optional | Agent / User | Standard/Advanced bible tasks | Approved concept & style | Layer B Production Bible | `references/03-world-and-assets.md` | Production Bible template | Completeness check | Step 19 |
| `templates/character-bible.md` | Layer A | Detailed canonical character identity sheet (`CHAR-###`) | **Planned** | Optional | Agent / User | Standard/Advanced character design | Character concepts | Layer B Character Bible | `references/03-world-and-assets.md` | Character Bible template | R4 attribute check | Steps 16, 19 |
| `templates/world-bible.md` | Layer A | Detailed location, room, & architecture sheet (`LOC-###`, `ROOM-###`) | **Planned** | Optional | Agent / User | Standard/Advanced world design | Setting concepts | Layer B World Bible | `references/03-world-and-assets.md` | World Bible template | R5 spatial check | Steps 17, 19 |
| `templates/asset-registry.md` | Layer A | Master ID registry separating static identity from dynamic state | **Planned** | Required | Agent / User | Any recurring-asset project | Characters, locations, props, vehicles | Layer B Asset Registry | `references/03-world-and-assets.md` | Asset Registry template | ID uniqueness check | Step 19 |
| `templates/continuity-ledger.md` | Layer A | Shot-by-shot opening, action, ending, & handoff ledger | **Planned** | Required | Agent / User | Multi-shot continuity tracking | Shot plan & Asset Registry | Layer B Continuity Ledger | `references/04-continuity-ledger.md` | Continuity Ledger template | Handoff chain check | Step 25 |
| `templates/scene-breakdown.md` | Layer A | Scene-level asset, location, & beat breakdown | **Planned** | Optional | Agent / User | Standard/Advanced pre-shot planning | Approved screenplay | Layer B Scene Breakdown | `references/05-cinematography-and-shots.md` | Scene Breakdown template | Scene coverage check | Step 31 |
| `templates/shot-list.md` | Layer A | Numbered shot plan with camera, audio, & duration budget | **Planned** | Required | Agent / User | Shot planning | Scene breakdown / script | Layer B Shot List | `references/05-cinematography-and-shots.md` | Shot List template | Duration feasibility check | Step 31 |
| `templates/flow-prompt-library.md` | Layer A | Individually copyable Google Flow prompt blocks | **Planned** | Required | Agent / User | Google Flow prompt generation | Shot list, assets, continuity | Layer B Flow Prompt Library | `references/06-google-flow-prompting.md` | Prompt Library template | R9/R10 completeness check | Step 31 |

### 2.4 Validation, Governance, and Documentation

| Path | Layer | Responsibility | Status | Req / Opt | Main Consumer | Load Condition | Inputs | Outputs | Dependencies | Source of Truth | Validation | Roadmap Step |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `docs/PROJECT_DESIGN_BRIEF.md` | Layer A | Approved `R1`–`R14` baseline, non-goals, & open questions | **Existing** | Required | Maintainers / Architects | Architecture or scope review | User requirements | Baseline contract | None | Baseline requirements | Step 1 & regression checks | Step 1 |
| `docs/ARCHITECTURE_DECISIONS.md` | Layer A | Workspace audit, tier choice, directory tree, & state strategy | **Existing** | Required | Maintainers / Architects | Architecture review | Workspace audit, baseline | Architecture decisions | `docs/PROJECT_DESIGN_BRIEF.md` | Architecture rationale | Consistency check | Step 1 |
| `docs/ROADMAP.md` | Layer A | 42-step, 8-phase implementation roadmap | **Existing** | Required | Maintainers | Step planning & gating | Project design brief | Phased execution plan | `docs/PROJECT_DESIGN_BRIEF.md` | Roadmap sequence | 42-step integrity check | Step 1 |
| `docs/FILE_ROLE_MATRIX.md` | Layer A | Inventory of all Layer A & Layer B files and roles | **Existing** | Required | Maintainers / Agent | Architecture & routing design | Architecture & roadmap | File-role inventory | `docs/ARCHITECTURE_DECISIONS.md` | File-role ownership | Completeness & status check | Step 3 |
| `schemas/skill-frontmatter.schema.json` | Layer A | JSON Schema (`Draft 2020-12`) for parsed `SKILL.md` frontmatter | **Existing** | Required | Validators / QA | Metadata validation | Parsed YAML frontmatter | Schema pass/fail | `references/metadata-validation-contract.md` | Frontmatter schema | JSON parse & fixture test | Step 2 |
| `tests/fixtures/skill-frontmatter-cases.json` | Layer A | 17 positive, negative, & warning metadata test cases | **Existing** | Required | QA / Validators | Metadata regression testing | Schema & contract | Expected test outcomes | `schemas/skill-frontmatter.schema.json` | Metadata test fixtures | Python/schema verification | Step 2 |
| `tests/test-scenarios.md` | Layer A | End-to-end continuity, intake, & prompt evaluation scenarios | **Planned** | Required | QA | Phase 7 evaluation | Complete skill package | Pass/fail QA results | `references/07-quality-control.md` | Evaluation test suite | Full regression run | Step 34 |
| `tests/qc-checklist.md` | Layer A | Repeatable validation & security/QC reporting rubric | **Planned** | Required | QA | Pre-release & deliverable audit | Skill outputs & examples | QC audit report | `references/07-quality-control.md` | QC rubric | Manual/automated audit | Step 35 |
| `examples/` | Layer A | Worked Tier S & Tier M example film packages | **Planned** | Optional | Users / QA | Reference or regression check | Skill templates & rules | Reference examples | `templates/*.md` | Worked examples | QC checklist pass | Step 36 |
| `docs/INSTALLATION.md` | Layer A | User setup, activation, & cross-session persistence guide | **Planned** | Required | End users | Installation / onboarding | Finalized `SKILL.md` | Setup instructions | `SKILL.md` | Installation guide | Walkthrough verification | Step 39 |
| `docs/RELEASE_NOTES.md` | Layer A | Versioned capabilities, verified Flow baseline, & limitations | **Planned** | Required | Users / Maintainers | Release | Final QA results | Release documentation | `docs/ROADMAP.md` | Release baseline | Pre-release gate | Step 41 |

---

## 3. Layer B: Individual Film-Production Workspace Documents

Generated per user project, scaled by the selected production-depth profile (Minimal / Standard / Advanced):

| Film Document | Layer | Canonical Owner Of | Created From (Layer A) | Scaled By Profile |
| :--- | :--- | :--- | :--- | :--- |
| `<film>/00-project-brief.md` | Layer B | Film title, logline, genre, canon status, active profile | `templates/project-overview.md` | Always (lightweight in Minimal) |
| `<film>/01-screenplay.md` | Layer B | Approved story events, scene headings, dialogue, action | `templates/screenplay-template.md` | Standard / Advanced (inline summary in Minimal) |
| `<film>/02-production-bible.md` | Layer B | Overall visual style, color palette, tonal rules | `templates/production-bible.md` | Standard / Advanced |
| `<film>/03-character-bible.md` | Layer B | Canonical static character identities (`CHAR-###`) | `templates/character-bible.md` | Standard / Advanced |
| `<film>/04-world-bible.md` | Layer B | Canonical locations, rooms, layouts, geography (`LOC-###`, `ROOM-###`) | `templates/world-bible.md` | Standard / Advanced |
| `<film>/05-asset-registry.md` | Layer B | Master ID map & relationships (`CHAR`, `LOC`, `ROOM`, `PROP`, `VEH`, `ENV`) | `templates/asset-registry.md` | Standard / Advanced |
| `<film>/06-continuity-ledger.md` | Layer B | Time-dependent state, opening/action/ending/handoff per clip | `templates/continuity-ledger.md` | Basic check in Minimal; Full in Standard/Advanced |
| `<film>/07-scene-breakdown.md` | Layer B | Scene-by-scene asset, location, & dramatic-beat mapping | `templates/scene-breakdown.md` | Standard / Advanced |
| `<film>/08-shot-list.md` | Layer B | Numbered shots, camera, blocking, lighting, audio, duration | `templates/shot-list.md` | Always (brief in Minimal) |
| `<film>/09-flow-prompts.md` | Layer B | Individually copyable Google Flow prompts per shot | `templates/flow-prompt-library.md` | Always |
| `<film>/10-revision-log.md` | Layer B | History of approved canon changes & affected downstream shots | `templates/project-overview.md` | Advanced (optional in Standard) |

