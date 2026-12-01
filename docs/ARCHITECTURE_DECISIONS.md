# Architecture Decisions: CineForge Director

**Status:** Step 1 Foundation Draft (Awaiting User Review)  
**Document Date:** 2026-11-30  

---

## 1. Workspace Audit Findings

Conducted on `2026-11-30` in `E:\Projects\All working projects\App projects working\CINEFORGE DIRECTOR (working)`:

- **Workspace State:** Empty directory (`0` existing files, `0` subdirectories). No existing skill package, documentation, templates, or tests were found. `[EXTERNAL FACT]`
- **Git Status:** Not a Git repository (`git status` returned `fatal: not a git repository`). No commit history or `.gitignore` exists. `[EXTERNAL FACT]`
- **Naming Collisions:** None. No existing files will be overwritten by creating the Step 1 `docs/` structure. `[EXTERNAL FACT]`
- **Available Local Tools (checked without installing):**
  - `git` (`2.56.1.windows.1`)
  - `node` (`v26.13.1`) & `npm`/`npx`
  - `python` (`3.15.2`)
  - Windows PowerShell
  - `rg` and `pwsh`: Not found. `[EXTERNAL FACT]`
- **Internet Access:** Available via `search_web` for checking current Google Flow / Veo documentation. `[EXTERNAL FACT]`

---

## 2. Source-Material Availability and Limitations

All six source documents referenced in the Step 1 instructions were checked against the workspace:

| # | Referenced Source Material | Availability Status | Notes / Limitations |
| :--- | :--- | :--- | :--- |
| 1 | `SkillForge_AI_QPIS_v1.0.md` | **UNAVAILABLE** | Not present in workspace. Methodology principles from Step 1 prompt are applied directly. |
| 2 | `beyond-seo-SKRIS_PROJECT_REPORT.md` | **UNAVAILABLE** | Not present in workspace. No contents claimed. |
| 3 | `beyondwords-main-SKRIS_PROJECT_REPORT.md` | **UNAVAILABLE** | Not present in workspace. No contents claimed. |
| 4 | `beyondseo-main-SKRIS_PROJECT_REPORT.md` | **UNAVAILABLE** | Not present in workspace. No contents claimed. |
| 5 | AI Film Director & Cinematic Production Expert method doc | **UNAVAILABLE** | Not present in workspace. No contents claimed. |
| 6 | Global World, Asset & Continuity Management System doc | **UNAVAILABLE** | Not present in workspace. No contents claimed. |

**Limitation Impact:** Because none of the six external reference files are present in the workspace, architecture decisions are grounded strictly in the 14 baseline user requirements (R1–R14), the Step 1 architectural guidelines, and verified public Google Flow documentation. If the user supplies those files later, `docs/ARCHITECTURE_DECISIONS.md` should be reconciled in Step 2–5.

---

## 3. Proposed Architecture Tier and Justification

- **Recommended Tier:** **Tier 2 — Modular File-Based Skill Package** (`SKILL.md` orchestrator + domain-specific `references/` + reusable `templates/` + `examples/` + `tests/`/`evals/`). `[RECOMMENDATION]`
- **Why This Tier (Lowest Sufficient Complexity):**
  - **Tier 1 (Single monolithic `SKILL.md`) is insufficient:** R1–R14 span intake routing, story diagnostics, screenwriting, character/world bibles, asset ID/state tracking, spatial-temporal continuity ledgers, shot design, Google Flow prompting, and QC. Packing all of this into a single prompt file would bloat context, degrade instruction adherence, and violate modular separation. `[INFERENCE]`
  - **Tier 3+ (Executable runtime, database, CLI, MCP server, or web service) is unjustified:** All core requirements (R1–R14) can be fulfilled through structured agent instructions, specialist reference modules, and portable Markdown project documents. Adding a runtime or database introduces installation friction, maintenance burden, and cross-platform failure modes without a proven requirement. `[RECOMMENDATION]`
- **Context-Window Efficiency:** Separating specialist modules into `references/` allows the agent to load only the modules needed for the user's current production phase and project scale (R14). `[INFERENCE]`

---

## 4. Proposed Directory Tree

```text
CINEFORGE DIRECTOR (working)/
├── SKILL.md                              # Main skill entry point, routing, and core rules
├── docs/
│   ├── PROJECT_DESIGN_BRIEF.md           # Approved requirements, scope, and boundaries
│   ├── ARCHITECTURE_DECISIONS.md         # Audit, tier choice, tree, and state strategy
│   ├── ROADMAP.md                        # 42-step phased implementation plan
│   ├── INSTALLATION.md                   # User/agent installation and usage guide (Phase 8)
│   └── RELEASE_NOTES.md                  # Versioning and release checklist (Phase 8)
├── references/
│   ├── 01-intake-and-scope.md            # Project state detection, R1/R14 scaling, questioning
│   ├── 02-story-and-script.md            # Directing critique, canon vs. edits, screenplay rules
│   ├── 03-world-and-assets.md            # Character/world design, IDs (CHAR-001, etc.), state
│   ├── 04-continuity-ledger.md           # Opening/action/ending/handoff state & spatial rules
│   ├── 05-cinematography-and-shots.md    # Shot design, blocking, duration feasibility, audio
│   ├── 06-google-flow-prompting.md       # Flow prompt structure & capability-verification rules
│   └── 07-quality-control.md             # Pre-delivery contradiction & feasibility audit
├── templates/
│   ├── project-overview.md               # Portable project canon & status header
│   ├── screenplay-template.md            # Standard scene/script formatting & edit-proposal block
│   ├── asset-registry.md                 # Stable asset IDs + permanent vs. transient state tables
│   ├── continuity-ledger.md              # Shot-by-shot handoff ledger template
│   ├── shot-list.md                      # Scene breakdown & shot plan template
│   └── flow-prompt-library.md            # Copyable per-shot Google Flow prompt template
├── examples/
│   ├── micro-scene-example/              # Minimalist R14 example (1 scene, lightweight docs)
│   └── short-film-example/               # Multi-scene example showing full continuity handoffs
└── tests/
    ├── test-scenarios.md                 # End-to-end & edge-case evaluation prompts
    └── qc-checklist.md                   # Repeatable validation rubric for skill outputs
```

---

## 5. Purpose of Each Proposed File and Directory

- **`SKILL.md`:** Activation triggers, role definition, non-negotiable guardrails (canon preservation, no silent plot invention, R14 scaling), workflow router, and pointers to `references/`.
- **`docs/`:** Governance, design brief, architecture decisions, 42-step roadmap, installation, and release documentation.
- **`references/`:** Seven focused specialist playbooks loaded on demand:
  1. `01-intake-and-scope.md` — Detects what artifacts the user already has and selects Minimal / Standard / Full documentation depth.
  2. `02-story-and-script.md` — Story diagnostics (R2) and screenplay creation/editing with strict Canon vs. Proposed Changes separation (R3, R13).
  3. `03-world-and-assets.md` — Permanent identity definitions and ID conventions (`CHAR-001`, `LOC-001`, `ROOM-001`, `PROP-001`, `VEH-001`, `ENV-001`) (R4–R6).
  4. `04-continuity-ledger.md` — Opening/action/ending/handoff state tracking, screen direction, eyelines, causality, damage, ownership (R7).
  5. `05-cinematography-and-shots.md` — Shot sizing, camera movement, performance, lighting, sound, and clip-duration realism (R8).
  6. `06-google-flow-prompting.md` — Copyable prompt assembly and R10 capability-verification protocol (R9–R10).
  7. `07-quality-control.md` — Cross-document contradiction checks before marking deliverables final (R11).
- **`templates/`:** User-portable Markdown templates that implement R12 (cross-session persistence without hidden memory).
- **`examples/`:** Reference outputs demonstrating R14 proportionality (micro-scene vs. multi-scene short film).
- **`tests/`:** Structured evaluation scenarios and QC rubrics to test skill behavior in Phase 7.

---

## 6. Dependencies (Required, Optional, Unjustified)

| Category | Item | Status | Rationale |
| :--- | :--- | :--- | :--- |
| **Required** | Markdown-capable AI Agent Host (`SKILL.md` reader) | Required | Core execution environment for the skill. |
| **Required** | Plain-text / Markdown file support | Required | Needed for `SKILL.md`, `references/`, `templates/`, and user-portable project files (R12). |
| **Optional** | Git (local version control) | Optional (Recommended) | Enables safe checkpoints during skill development and for user film projects. |
| **Optional** | Web search / doc-fetch capability | Optional (Recommended) | Supports R10 live verification of Google Flow / Veo capabilities when needed. |
| **Unjustified (Currently)** | Python / Node.js executable scripts | Unjustified | No repeatable deterministic task currently requires code; may be reconsidered in Phase 7 only if justified. |
| **Unjustified (Currently)** | Database (SQLite/Postgres), CLI, MCP Server, Web UI | Unjustified | Adds complexity and maintenance burden not required by R1–R14. |
| **Unjustified (Currently)** | Paid third-party APIs / Google Flow automation | Unjustified | Skill generates copyable prompts for user execution; direct API generation is out of scope. |

---

## 7. State and Continuity-Document Strategy

1. **Externalized, User-Owned State (R12):** All project canon, asset definitions, and continuity handoffs live in portable Markdown documents stored in the user's project folder (never in hidden agent memory).
2. **Two-Layer Asset Model (R6):**
   - **Identity Layer (Static):** `CHAR-001`, `LOC-001`, `ROOM-001`, `PROP-001`, `VEH-001`, `ENV-001` permanent traits and first appearance.
   - **State Layer (Dynamic):** Shot-indexed condition, position, ownership, and authorized transformations.
3. **Shot Handoff Chain (R7):** Each shot explicitly consumes the prior shot's `Handoff State` as its `Opening State`, preventing drift across multi-clip Google Flow sequences.
4. **Proportional Scaling (R14):**
   - *Tier S (Single Scene / Micro-Short):* Combined lightweight Project Sheet + Continuity & Shot Prompts.
   - *Tier M (Short Film / Multi-Scene):* Separate Screenplay, Asset Registry, Continuity Ledger, Shot List, and Flow Prompt Library.
   - *Tier L (Feature / Episodic):* Per-act/per-episode modular folders sharing a master Asset Registry.

---

## 8. Security, Privacy, Portability, and Maintenance

- **Security & Privacy:** Skill files and templates must never contain API keys, credentials, or private user data. No third-party scripts are executed.
- **Portability:** Pure Markdown + UTF-8 text ensures zero vendor lock-in; users can edit project files in any editor and re-upload them to any compatible AI session.
- **Maintenance:** Volatile Google Flow model/UI details are isolated inside `references/06-google-flow-prompting.md` with explicit verification dates and `[NEEDS VERIFICATION]` guards, so platform updates only require editing one file.

---

## 9. Decisions Awaiting Approval

1. **Git Initialization:** Approve running `git init` and creating an initial checkpoint commit after Step 1.
2. **Target Skill Host(s):** Confirm whether the skill should target Antigravity only or also include compatibility metadata for other agents.
3. **Template Serialization Style:** Confirm pure Markdown tables vs. hybrid Markdown + YAML frontmatter for project state documents.
4. **Phase 7 Validation Tooling:** Confirm whether Phase 7 should remain strictly rubric/scenario-based or evaluate a zero-dependency ID/handoff linter script.

