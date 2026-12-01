# Resource Architecture, Routing, and Data-Ownership Rules

**Status:** Step 3 Deliverable  
**Last Updated:** 2026-11-30  
**Related Matrix:** [FILE_ROLE_MATRIX.md](../docs/FILE_ROLE_MATRIX.md)  

> [!NOTE]
> Paths marked `(Planned)` do not exist yet in Step 3 and will be created in their assigned roadmap steps. Do not treat planned files as active runtime dependencies until implemented.

---

## 1. Always-Load Resources (Minimal Core)

On every valid activation, the agent loads **only** the minimal core:
1. `SKILL.md` *(Planned)* — Entry-point workflow router and core guardrails:
   - Creative ownership (Canon vs. Proposed Changes vs. Assumptions).
   - Safety & host permission precedence.
   - Honest tool/Google Flow capability claims (R10).
   - Continuity invariants (identity vs. state, handoff chain).
2. `references/01-intake-and-scope.md` *(Planned)* — Only during initial intake or when the active production profile is undetermined.

Specialist references (`02` through `07`) and templates are **never** bulk-loaded on startup; they are loaded strictly on demand.

---

## 2. Intent-Based Routing Table (14 Request Categories)

| # | Request Category | User Intent | Required References | Optional References | Required Project Inputs (Layer B) | Expected Deliverables | Preconditions & Prior-Doc Consultation | Completion Boundary |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **New film concept** | Turn raw idea into structured concept/beats | `01-intake-and-scope.md` *(Planned)*, `02-story-and-script.md` *(Planned)*, `production-complexity-profiles.md` | `03-world-and-assets.md` *(Planned)* | Raw premise or logline | Intake summary, profile recommendation, story diagnostics, beat sheet | None (new project). Ask focused questions only for material gaps. | Approved concept/beats; do not jump to shot prompts unasked. |
| 2 | **Analyze incomplete story** | Diagnose gaps, stakes, logic, or ending | `01-intake-and-scope.md` *(Planned)*, `02-story-and-script.md` *(Planned)* | — | Partial notes or outline | R2 diagnostic report + focused questions + proposed options | Consult any existing brief/notes first. Separate proposals from canon. | Diagnostics delivered; await user canon decisions. |
| 3 | **Edit existing screenplay** | Revise/polish a user-supplied script | `02-story-and-script.md` *(Planned)* | `04-continuity-ledger.md` *(Planned)* | Supplied screenplay | Proposed-changes diff + revised script (pending approval) | **Consult prior brief/script.** Never silently overwrite approved canon. | Proposed edits presented for user approval. |
| 4 | **Write screenplay from scratch** | Draft scenes/dialogue from approved beats | `02-story-and-script.md` *(Planned)* | `03-world-and-assets.md` *(Planned)* | Approved concept / beat sheet | Formatted screenplay (`01-screenplay.md`) | **Consult approved concept/character notes.** | Screenplay draft delivered for canon sign-off. |
| 5 | **Design new character** | Create canonical character identity (`CHAR-###`) | `03-world-and-assets.md` *(Planned)* | `02-story-and-script.md` *(Planned)* | Story role / screenplay mentions | Character Bible entry + Asset Registry ID | **Consult screenplay & existing Asset Registry** to avoid ID collisions. | Character identity locked (pending user approval). |
| 6 | **Establish/revise location** | Define or update `LOC-###` / `ROOM-###` | `03-world-and-assets.md` *(Planned)* | `04-continuity-ledger.md` *(Planned)* | Script setting / spatial needs | World Bible entry + layout/geography notes | **Consult existing World Bible & Continuity Ledger** if revising. | Location specs updated + change-impact flagged if revised. |
| 7 | **Update recurring assets** | Add/modify `PROP-###`, `VEH-###`, `ENV-###` | `03-world-and-assets.md` *(Planned)* | `04-continuity-ledger.md` *(Planned)* | Asset details & scene context | Updated Asset Registry entry | **Consult Asset Registry.** Separate permanent identity from state. | Registry updated; dependent shots flagged if identity changed. |
| 8 | **Resolve continuity error** | Fix spatial, prop, injury, or timeline contradiction | `04-continuity-ledger.md` *(Planned)* | `03-world-and-assets.md` *(Planned)*, `05-cinematography-and-shots.md` *(Planned)* | Conflicting shots/clips + Asset Registry + Continuity Ledger | Root-cause diagnosis + corrected handoff states | **Must consult affected asset records & prior clip states.** | Contradiction resolved and handoff chain repaired. |
| 9 | **Create scene breakdown** | Map scenes to beats, locations, and assets | `05-cinematography-and-shots.md` *(Planned)* | `03-world-and-assets.md` *(Planned)* | Approved screenplay + Asset Registry | Scene Breakdown (`07-scene-breakdown.md`) | **Consult approved screenplay & Asset Registry.** | Breakdown complete; ready for shot planning. |
| 10 | **Design shots & storyboards** | Plan shot sizes, angles, camera, audio, duration | `05-cinematography-and-shots.md` *(Planned)*, `04-continuity-ledger.md` *(Planned)* | `03-world-and-assets.md` *(Planned)* | Scene breakdown/script + Asset Registry | Numbered Shot List + Continuity Ledger entries | **Consult script, assets, and prior shot handoffs.** Check clip duration feasibility. | Shot list & continuity handoffs verified. |
| 11 | **Generate Google Flow prompts** | Produce copyable per-shot video prompts | `06-google-flow-prompting.md` *(Planned)* | `04-continuity-ledger.md` *(Planned)*, `07-quality-control.md` *(Planned)* | Approved Shot List + Asset Registry + Continuity Ledger | Copyable Flow Prompt Library (`09-flow-prompts.md`) | **Consult current assets, shot plan, and clip states.** Verify Flow capabilities (R10). | Prompts delivered with QC check & copyable blocks. |
| 12 | **Review generated footage** | Inspect clip results vs. prompt/continuity & plan fixes | `04-continuity-ledger.md` *(Planned)*, `06-google-flow-prompting.md` *(Planned)*, `07-quality-control.md` *(Planned)* | `05-cinematography-and-shots.md` *(Planned)* | User's clip observations + Shot List + Continuity Ledger | Deviation diagnosis + revised prompt or handoff update | **Consult target shot's opening/ending state & asset IDs.** | Revision plan delivered; do not rewrite unrelated scenes. |
| 13 | **Plan editing, audio, & post** | Assembly order, transitions, soundscape, pacing | `07-quality-control.md` *(Planned)*, `05-cinematography-and-shots.md` *(Planned)* | `06-google-flow-prompting.md` *(Planned)* | Shot list / generated clips | Post-production assembly & audio notes | **Consult Shot List.** Do not regenerate an already-approved screenplay. | Post-production guide delivered. |
| 14 | **Resume from saved docs** | Continue a project in a new session | `01-intake-and-scope.md` *(Planned)* | Specialist ref matching next task | User-supplied Layer B documents | Canon/state summary + identified next task | **Read all supplied Layer B docs first.** Never rely on hidden memory. | State reconstructed; await confirmation or execute next task. |

---

## 3. Dependency-Based Loading Rules

1. **Targeted Loading:** A script-editing request loads `02-story-and-script.md` *(Planned)* without loading cinematography or Google Flow references.
2. **Continuity Repairs:** Must load affected asset records (`03-character-bible.md` / `05-asset-registry.md`), relevant prior clip states (`06-continuity-ledger.md`), and `04-continuity-ledger.md` *(Planned)*.
3. **Prompt Generation:** Must consume currently approved character, location, shot, and state records—never stale drafts.
4. **Post-Production:** Does not re-open or regenerate an already-approved screenplay.
5. **Ripple Review:** Modifying an approved asset triggers impact review on dependent shots/scenes rather than blindly rewriting unrelated project files.

---

## 4. Source-of-Truth Rules & Conflict Resolution

| Domain | Canonical Owner (Layer B) | Rule |
| :--- | :--- | :--- |
| **Character Identity** | `03-character-bible.md` | Owns permanent facial traits, proportions, hair, voice, and authorized costumes. |
| **Asset IDs & Relationships** | `05-asset-registry.md` | Owns `CHAR-###`, `LOC-###`, `ROOM-###`, `PROP-###`, `VEH-###`, `ENV-###` mappings. |
| **Time-Dependent State** | `06-continuity-ledger.md` | Owns injuries, damage, wet/dirty states, prop ownership, and open/closed states per shot. |
| **Story Events & Dialogue** | `01-screenplay.md` | Owns accepted plot beats, scene order, and spoken dialogue. |
| **Temporary Framing** | `08-shot-list.md` | May specify a temporary pose, expression, or camera angle without altering canonical identity. |

**Conflict Policy:** When two authoritative documents disagree, the agent **must** flag the conflict, cite both sources, and request user clarification—never silently pick whichever description appeared most recently.

---

## 5. Progressive Disclosure Sequence

1. Load `SKILL.md` *(Planned)* entry point.
2. Classify request category and production-depth profile (`Minimal` / `Standard` / `Advanced`).
3. Load only the required specialist reference(s) from `references/`.
4. Load only the template(s) needed for the requested deliverables.
5. Read only the Layer B project documents relevant to the active scene/task *(Exception: global continuity audits require consulting all relevant asset records and prior clip handoffs)*.
6. Run dependency and contradiction checks before presenting final output.

---

## 6. Architecture & Data-Ownership Invariants (Rules A–H)

- **Rule A — One canonical owner per fact:** Other files may reference a fact by ID or link, never independently redefine it.
- **Rule B — Stable identity, changing state:** Permanent traits (face, architecture) live in Bibles/Registry; transient states (injury, bloodstain, held prop) live in the Continuity Ledger.
- **Rule C — Production artifacts are versionable:** Revisions must support tracing which downstream scenes, shots, and prompts are affected.
- **Rule D — Asset identifiers remain stable:** Never silently recycle an existing `CHAR-###`, `LOC-###`, `PROP-###`, etc., for a different entity.
- **Rule E — Continuity is checked at relevant boundaries:** Consecutive continuous-time clips must match `previous.ending_state` → `next.opening_state` unless an explicit transition explains the difference.
- **Rule F — User-approved canon has priority:** Recommendations never silently overwrite approved decisions.
- **Rule G — Runtime capabilities are separate from creative desires:** A profile may ask for voice/start-frame references, but `06-google-flow-prompting.md` *(Planned)* must verify model support before assuming it works.
- **Rule H — Avoid unnecessary persistence:** A file-based Markdown workspace is the default; a database is not required for Asset Registries or Continuity Ledgers.

---

## 7. Cross-Reference & Dependency Policy

- All local paths must be relative to the skill root (Layer A) or film project root (Layer B).
- Reference files must never present planned/unimplemented files as existing runtime tools.
- Templates must link to their authoritative reference instructions once those references exist.
- Circular reference loops (e.g., File A requiring File B which requires File A) are prohibited.
- Generated Layer B documents must record their film project name and revision/date.
- Layer B film assets must never be mixed into Layer A skill files.

