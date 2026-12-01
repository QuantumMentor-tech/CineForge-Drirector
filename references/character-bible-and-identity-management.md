# Character Bible, Canonical Identity, and Character Record System

**Status:** Step 16 Deliverable (Phase 4: Production Bible & Asset Design)  
**Last Updated:** 2026-11-30  
**Related References:** [dialogue-writing-and-character-voice.md](dialogue-writing-and-character-voice.md) | [screenplay-drafting-and-formatting.md](screenplay-drafting-and-formatting.md) | [creative-approval-and-canon-control.md](creative-approval-and-canon-control.md) | [operating-modes.md](operating-modes.md)  
**Templates:** [film-character-bible.md](../templates/film-character-bible.md) | [character-identity-record.md](../templates/character-identity-record.md) | [character-voice-profile.md](../templates/character-voice-profile.md)

---

## 1. Character Bible Architecture

Keep the Character Bible modular and non-duplicative:
- **Master Character Bible (`templates/film-character-bible.md`):** Concise cast index, `CHAR-###` conventions, links to individual records, record status, and unresolved cast decisions. *Never paste full biographies or scene-by-scene state logs here.*
- **Individual Character Identity Record (`templates/character-identity-record.md`):** Canonical identity for one character (`CHAR-###`), linking to screenplays, `templates/character-voice-profile.md` *(without duplicating it)*, visual references, relationships, and decisions.
- **Boundary Rules:** Do not turn the Character Bible into a Continuity Ledger (chronological physical/knowledge state) or an Asset Registry (full prop/vehicle/location relationship map). Populate only fields justified by the character's importance (minor roles need minimal records).

---

## 2. Canonical Identity Model & Provenance

Distinguish four layers without inventing missing details:
1. **Canonical Identity:** Stable `CHAR-###`, full name, approved aliases/titles, narrative role, age range, defining physical/visual traits, species (if relevant), core personality, essential history, established relationships.
2. **Profile Information:** Tendencies, motivations, short/long-term goals, fears, values, abilities/limits, personal contradictions *(nuanced tendencies, not rigid labels)*.
3. **Visual Identity:** General build, face, hair, proportions, markings, canonical styling/wardrobe conventions *(never invent exact scars, eye colors, or measurements without user/source support)*.
4. **Story Identity:** Narrative function, conflict stake, story constraints *(not fixed archetypes)*.

**Provenance Labels:** Reuse `USER-PROVIDED`, `SOURCE-DERIVED`, `APPROVED`, `PROPOSED`, `ASSUMPTION`, `UNRESOLVED`, `REJECTED`, `SUPERSEDED`. Apply domain-specific source authority when screenplay and character notes disagree.

---

## 3. Character Record Contract (11 Sections)

Each individual record supports (omitting unused fields): (1) **Identification** (`CHAR-###`, name, aliases, status, source), (2) **Summary**, (3) **Canonical Physical & Visual Traits**, (4) **Personality & Behavior** *(note situational exceptions)*, (5) **Motivation & Objectives**, (6) **Background & History** *(film-relevant only)*, (7) **Knowledge & Secrets** *(enduring knowledge only; acquisition timing belongs to script/continuity)*, (8) **Relationships** *(link `CHAR-###` IDs; separate stable facts from scene arguments)*, (9) **Dialogue & Voice Reference** *(link only)*, (10) **Source References & Evidence**, (11) **Open Decisions**.

---

## 4. Canonical Identity vs. Temporary State

| Category | Examples | Where Tracked |
| :--- | :--- | :--- |
| **Stable Identity** | `CHAR-###`, facial structure, canonical hair, permanent scars/markings, core build | **Character Bible** (`character-identity-record.md`) |
| **Temporary Scene State** | Wet/muddy/bloody clothes, temporary injuries, disguise, pose, held prop, emotional crisis | **Continuity / Scene Notes** *(never overwrite Character Bible)* |
| **Permanent Transformation** | Authorized lasting haircut, permanent scar, canonical redesign | **Approved Revision** in Character Bible + flag downstream refs |

*Ambiguous traits:* Check source authority; if unclear and material, mark provisional or ask user rather than locking as permanent canon.

---

## 5. Naming, Identifiers, Relationships, and Knowledge

- **Stable `CHAR-###` IDs:** Assign one unique ID per distinct character (`CHAR-001`, `CHAR-002`...). Never recycle IDs after deletion/retirement, never merge two characters sharing a name, and preserve the ID across renames. Merging/splitting characters requires explicit user authorization.
- **Names & Aliases:** Separate canonical name, common name, alias, title, former name, and deliberate audience concealment *(do not leak concealed secrets in public pitches)*.
- **Relationships:** Distinguish established relationship facts (siblings) from temporary scene dynamics (arguing) or unconfirmed emotional interpretations.
- **Character Knowledge:** Distinguish enduring character knowledge from audience knowledge. If a scene violates knowledge chronology, flag the gap—never invent an off-screen briefing scene.

---

## 6. Revisions, Voice Integration, and QA Checklist

- **Revisions & Supersession:** Apply `MECHANICAL_CORRECTION` / `LOW_IMPACT_IMPROVEMENT` within scope; require authorization for `CANON_AFFECTING_CHANGE` (redesigns, backstory/relationship shifts, permanent transformations). Record `SUPERSEDED` history and report unupdated downstream files honestly.
- **Voice Integration:** Link `templates/character-voice-profile.md` via `CHAR-###`; never copy its full text into the Character Bible, never let it override the Character Bible, and never auto-generate profiles for minor characters.
- **13-Point QA Checklist:** Verify (1) Identity integrity, (2) Source support, (3) Provenance clarity, (4) Physical consistency, (5) Personality nuance, (6) Motivation support, (7) Relationship integrity, (8) Knowledge integrity, (9) State separation, (10) Cross-reference accuracy, (11) Revision integrity, (12) Appropriate completeness, and (13) Downstream usability.

