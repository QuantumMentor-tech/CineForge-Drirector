# Film Shot List

> Organizes a scene's shots in **narrative sequence order** while preserving each shot's stable `SHT-###` ID and distinguishing `shooting_order`. Use `N/A`, `UNRESOLVED`, or `ASSUMPTION` for unavailable/optional fields rather than inventing specs.

---

## A. Sequence Information

- **Project / Film ID:** `<Title or ID>`
- **Scene ID & Slugline:** `SCN-###` — `<INT./EXT. PLACE - TIME>`
- **Scene Breakdown / Brief Reference:** `<Ref or Version>`
- **Shot-List Revision:** `<Rev 1.0>` | **Source Screenplay Revision:** `<Draft / Rev>`
- **Production-Depth Profile:** `<minimal | standard | advanced>`
- **Creative Approval Status:** `<APPROVED | PROPOSED | AWAITING_APPROVAL | BLOCKED>`
- **Visual-Intent Statement:** `<Primary visual objective, audience relationship, emotional shift, spatial facts, concealment/reveal rules, and continuity constraints>`

---

## B. Shot Inventory (Ordered by `narrative_order`)

| Shot ID | Narr. Order | Shoot Order | Beat | Title / Purpose | Size & Angle | Composition & Movement | Lens / Focus Intent | Primary Subject & Action (Start -> End) | FG / BG & Spatial / Screen Direction | Continuity & Adjacent-Shot Link | Coverage Type | Status & Provenance | Unresolved / Notes |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SHT-001` | 1 | 1 | `B1` | `<Establish space & CHAR-001 entry>` | `<WS / Eye-level>` | `<Doorway frame; static>` | `<Wide FOV; deep focus>` | `<CHAR-001 enters north door -> pauses at threshold>` | `<FG: coat rack; BG: counter; moves north-to-center>` | `<WARD-001 dry; leads to SHT-002>` | `Required` | `PROPOSED` | `<None>` |

*(For `standard` or `advanced` scenes with dense blocking, pair rows with per-shot `cinematic-shot-record.md` entries instead of overloading table cells.)*

---

## C. Coverage Summary

- **Essential Story Actions Covered:** `<List beats / state changes covered>`
- **Essential Reactions & Reveals Covered:** `<List key reactions and timed reveals>`
- **Important Spatial Transitions:** `<Entry/exit portals, axis anchors, motivated axis crossings>`
- **Missing Coverage (Gaps):** `<None | Unshown state change, missing reaction, unclear entrance/exit>`
- **Redundant / Potentially Unnecessary Coverage:** `<None | Flagged SHT-###>`
- **Optional / Alternative Shots:** `<List Optional SHT-### proposals and trade-offs>`
- **Major Continuity Risks:** `<List screen-direction, eyeline, or prop-state risks>`

---

## D. Sequence Review & Readiness

- **Visual Progression & Rhythm:** `<Assessment of scale/angle/movement progression>`
- **Spatial Clarity & Eyelines:** `<180-degree axis and eyeline verification>`
- **Emotional & Narrative Coherence:** `<Alignment with scene visual-intent statement>`
- **Compliance with Approved Creative Intent:** `<Verified against approved look/canon | Deviations flagged>`
- **Readiness Classification:** `<Ready | Ready with assumptions | Blocked | Awaiting approval>` — **Reason:** `<Explicit justification>`
- **Remaining Dependencies & Open Questions:** `<List items requiring user decision before Step 24+>`

