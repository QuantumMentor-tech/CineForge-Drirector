# CineForge Director

**CineForge Director** is a reusable, documentation-first AI filmmaking and production-planning skill. It guides creators from an initial film concept or existing screenplay through story structure, character and world bibles, asset tracking, global continuity, scene breakdowns, cinematography, copyable **Google Flow** video prompts, generated-clip tracking and review, editorial assembly, sound design, visual finishing, and post-production handoff.

> [!IMPORTANT]
> **Documentation-First AI Skill:** CineForge Director is a structured skill (`SKILL.md` + `references/` + `templates/` + `schemas/` + deterministic Python QA checks). It is **not** a standalone video renderer, nonlinear editor, audio workstation, or automated Google Flow API client.

---

## Core Capabilities

- **Intake & Concept Development:** Classifies requests into 11 operating modes and scales documentation depth via `minimal`, `standard`, and `advanced` profiles ([SKILL.md](SKILL.md)).
- **Story, Structure & Screenplay:** Concept critique, loglines/synopses/pitches, beat sheets & outlines, screenplay drafting, and character-voice dialogue revision.
- **Production Bibles & Continuity:** Canonical Character Bible, Character Visual Design, World Bible, Location Bible, Production Asset Registry, and Global Continuity Ledger.
- **Scene, Shot & Google Flow Prompting:** 14-step scene breakdowns (`SCN-###`), cinematography & shot lists (`SHT-###`), capability-aware Google Flow prompts, and cross-clip sequence handoffs (`SEQ-###`, `CLP-###`, `HND-###`).
- **Generation Tracking & Post-Production Planning:** Generation-run records (`RUN-###`), candidate registers (`CND-###`), evidence-based clip reviews (`REV-###`), editorial plans (`EDT-###`), sound cue sheets (`AUD-###`, `CUE-###`), visual-look bibles (`LOOK-###`), and master-delivery specifications (`MDS-###`).

---

## Repository Map

| Path | Purpose |
| :--- | :--- |
| [SKILL.md](SKILL.md) | Concise runtime entry point, YAML frontmatter, guardrails, and selective reference router |
| `references/` | Specialist workflow, continuity, cinematography, prompting, post-production, and QA references |
| `templates/` | Reusable Layer B production templates and `profiles/` checklists |
| `schemas/` | JSON Schemas (`skill-frontmatter.schema.json`, `film-project-workflow.schema.json`) |
| `scripts/` | Zero-dependency static integrity validator ([validate_static_integrity.py](scripts/validate_static_integrity.py)) and packaging tool ([package_tool.py](scripts/package_tool.py)) |
| `tests/` | Executable Python `unittest` suites (`functional/`, `integration/`, `adversarial/`, `packaging/`) and `fixtures/` |
| `docs/` | Architecture decisions, roadmap, traceability matrices, user/developer guides, QA, and release/closure reports |
| `release/` | Authoritative package manifest ([package-manifest.json](release/package-manifest.json)) and release candidates (`candidates/`) |

---

## Getting Started

1. Read [Getting Started Guide](docs/GETTING_STARTED.md) for first-use setup and example prompts.
2. Review [End-to-End Workflow Guide](docs/WORKFLOW_GUIDE.md) and [Canon & Source-of-Truth Guide](docs/CANON_AND_SOURCE_OF_TRUTH.md).
3. Load [SKILL.md](SKILL.md) in an Agent Skills-compatible host, or build/verify a portable ZIP package with [Packaging & Distribution Guide](docs/PACKAGING_AND_DISTRIBUTION.md).

---

## Documentation Navigation

- **Full Task-Based Index:** [docs/INDEX.md](docs/INDEX.md)
- **User Guides:** [Getting Started](docs/GETTING_STARTED.md) | [Workflow Guide](docs/WORKFLOW_GUIDE.md) | [Canon & Source of Truth](docs/CANON_AND_SOURCE_OF_TRUTH.md) | [Troubleshooting](docs/TROUBLESHOOTING.md)
- **Maintainer Guides:** [Developer Guide](docs/DEVELOPER_GUIDE.md) | [Testing Guide](docs/TESTING_GUIDE.md) | [Documentation Coverage Matrix](docs/DOCUMENTATION_COVERAGE_MATRIX.md)
- **Packaging & Release:** [Packaging & Distribution](docs/PACKAGING_AND_DISTRIBUTION.md) | [Release Notes](docs/RELEASE_NOTES.md) | [Release Acceptance Matrix](docs/RELEASE_ACCEPTANCE_MATRIX.md) | [Step 42 Closure Report](docs/STEP_42_PROJECT_CLOSURE_REPORT.md)
- **Architecture & QA:** [Project Design Brief](docs/PROJECT_DESIGN_BRIEF.md) | [Architecture Decisions](docs/ARCHITECTURE_DECISIONS.md) | [Roadmap](docs/ROADMAP.md) | [Test Coverage Matrix](docs/TEST_COVERAGE_MATRIX.md)

---

## Known Limitations & Licensing

- **AI Host Dependency:** Live conversational routing and creative prose depend on the user's AI host/model; live LLM execution, live AI-host import, and live Google Flow UI checks remain `NOT RUN` / `NEEDS_VERIFICATION` in this offline repository.
- **Evidence Discipline:** Prompts, plans, and templates never prove a video was generated, inspected, mixed, graded, or exported without supplied evidence.
- **Creative Ownership:** Substantive and canon-affecting changes require explicit user approval.
- **Licensing:** Licensed under the [MIT License](LICENSE).

