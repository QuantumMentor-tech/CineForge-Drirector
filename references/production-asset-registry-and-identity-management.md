# Production Asset Registry and Identity Management

**Status:** Step 20 Deliverable (Phase 4: Production Bible & Asset Design)  
**Last Updated:** 2026-12-01  
**Related References:** [location-bible-and-spatial-design.md](location-bible-and-spatial-design.md) | [character-bible-and-identity-management.md](character-bible-and-identity-management.md) | [world-bible-and-world-rules-management.md](world-bible-and-world-rules-management.md) | [creative-approval-and-canon-control.md](creative-approval-and-canon-control.md)  
**Templates:** [film-production-asset-registry.md](../templates/film-production-asset-registry.md) | [production-asset-record.md](../templates/production-asset-record.md)

---

## 1. Registry Architecture & Layer Boundaries

- **Master Production Asset Registry (`templates/film-production-asset-registry.md`):** Concise navigable index of `PROP-###`, `VEH-###`, `WARD-###`, `ACC-###`, `SET-###`, `ENV-###`, `DEV-###`, and `GROUP-###` records. *Never dump full asset records or scene-by-scene condition logs here.*
- **Individual Asset Record (`templates/production-asset-record.md`):** Canonical identity, distinguishing traits, functional constraints, approved variants, associations, and dependencies for one asset (or controlled group).
- **Layer Boundaries:** Character Bible (`CHAR-###`) = character identity; Location Bible (`LOC-###`) = fixed place/layout; World Bible (`WR-###`) = general world/tech rules; Asset Registry = reusable object identity; Continuity Ledger = changing possession, placement, and damage over time.

---

## 2. Asset Categories & Inclusion Filter

Register an asset only when narrative importance, reuse, visual consistency, or continuity risk justifies it—never register incidental background cups, pens, lighting cues, camera angles, or momentary hand positions:
- **Props (`PROP-###`):** Handheld/story-critical objects, tools, keys, keepsakes, containers.
- **Vehicles (`VEH-###`):** Type, appearance, markings, configuration, functional limits *(no invented specs)*.
- **Wardrobe (`WARD-###`):** Reusable approved costume designs/ensembles *(no full wardrobe-continuity engine here)*.
- **Accessories (`ACC-###`):** Independently tracked jewelry, glasses, bags *(keep aligned with Character Bible)*.
- **Furniture / Set Pieces (`SET-###`):** Recurring desks, thrones, lab tables *(distinct from fixed location layout)*.
- **Fictional Devices (`DEV-###`):** Appearance, capabilities, world-rule limits *(link World Bible instead of duplicating rules)*.
- **Environmental Objects (`ENV-###`):** Statues, signs, murals managed as reusable assets.
- **Grouped Assets (`GROUP-###`):** Single unit when controlled together; link child IDs when components are independently tracked.

---

## 3. Stable Identifier Rules

- Reuse existing `PROP-###`, `VEH-###`, `ENV-###` prefixes plus `WARD-###`, `ACC-###`, `SET-###`, `DEV-###`, `GROUP-###`.
- **Immutability:** Never recycle retired IDs; never create new IDs for camera angles, temporary dirt/damage, or renames.
- **Distinct Entities:** Assign separate IDs to lookalike physical objects when individual identity matters (e.g., two identical keys). Never assign object IDs to characters (`CHAR-###`) or locations (`LOC-###`).

---

## 4. Identity vs. Variants vs. Temporary State

| Concept | Definition | Handling |
| :--- | :--- | :--- |
| **Canonical Asset** | Stable underlying object identity (shape, materials, markings, function) | Locked in `production-asset-record.md` |
| **Approved Variant** | Formally approved reusable alternate configuration (e.g., active/inactive) | Documented inside asset record with scope |
| **Temporary State** | Wet/dry, dirt, held by `CHAR-###`, parked/moving, open/closed, temporary damage | Tracked in Continuity Ledger *(never promotes to variant/identity)* |
| **Permanent Change / Destruction** | Authorized lasting damage, modification, or destruction | Log with scene boundary; never delete historical record of destroyed asset |

---

## 5. Associations, Dependencies, Review & Revisions

- **Associations ≠ Possession/Presence:** Linking `PROP-001` to `CHAR-001` or `LOC-002` records canonical association, **not** that the character holds it or the room contains it in every scene.
- **Consistency Review (Qualitative Only):** Stage 1 Source → Stage 2 Observable Scope → Stage 3 Compare (separate perspective/lighting/state from real mismatch) → Stage 4 Classify (`CRITICAL_MISMATCH`, `MAJOR_MISMATCH`, `MINOR_MISMATCH`, `UNVERIFIED`, `NO_MATERIAL_MISMATCH_IDENTIFIED`) → Stage 5 Narrow correction *(never mutate canon to match a flawed image)*.
- **Revisions & Incomplete Propagation:** Follow [creative-approval-and-canon-control.md](creative-approval-and-canon-control.md); mark replaced designs `SUPERSEDED` and honestly list any dependent docs/prompts not yet updated.

