# Scene Production Brief (`SCN-###`)

> Compact 12-item handoff packet for downstream cinematography, shot planning, and prompt authoring. Generated from the approved (or explicitly flagged) Film Scene Breakdown without requiring downstream steps to reload the full screenplay.

1. **Scene Identity & Placement:**
   - **Scene ID:** `SCN-###` | **Order Index:** `<N>` | **Act / Sequence:** `<Act X / Seq Y>`
   - **Slugline:** `<INT./EXT. PLACE - TIME>` | **Elapsed Time:** `<Continuous | +Offset>`
   - **Lineage (if any):** `<Original | split_from: SCN-### | merged_from: ...>`

2. **Workflow Status, Readiness & Provenance:**
   - **Workflow Status:** `<NOT_STARTED | IN_PROGRESS | NEEDS_INPUT | AWAITING_APPROVAL | BLOCKED | COMPLETE | SKIPPED>`
   - **Production Readiness Tier:** `<Ready | Ready with assumptions | Blocked or awaiting approval>`
   - **Source Provenance:** `<APPROVED | PROPOSED | SOURCE-DERIVED>`

3. **Dramatic Core:**
   - **Objective:** `<1 sentence>`
   - **Conflict & Stakes:** `<1–2 sentences>`
   - **Turning Point & Outcome:** `<1 sentence>`

4. **Numbered Beat Summary:**
   - `B1`: `<Setup>`
   - `B2`: `<Escalation>`
   - `B3`: `<Turn / Climax>`
   - `B4`: `<Exit / Handoff>`

5. **Active Characters & Blocking / Emotional Arc:**
   - `CHAR-###`: `<Entry state -> key blocking intent -> emotional shift -> exit state>`
   - `GROUP-###`: `<Presence & reaction>`

6. **Canonical Location & Spatial Zones:**
   - `LOC-###`: `<Location name>` | **Zones:** `<Active sub-zones>` | **Portals:** `<Entry/Exit>` | **Constraints:** `<Sightlines / spatial limits>`

7. **Required Assets & State Transitions:**
   - `<PROP-### / WARD-### / VEH-### / ...>`: `<Hero/BG> — <Entry state -> Exit state>`

8. **World-Rule & Tone Guardrails:**
   - `<WR-###>`: `<Key physical, era, tech, or tonal constraint>`

9. **Atmosphere, Lighting & Sound Cues:**
   - **Lighting:** `<Practical/natural motivation>`
   - **Atmosphere:** `<Weather/air/particles>`
   - **Sound:** `<Key ambient & diegetic cues>`

10. **VFX / SFX & Practical Staging Notes:**
    - `<Practical/VFX/SFX requirements; no shot list or Flow prompts>`

11. **Safety, Policy & Content-Boundary Flags:**
    - `<None | Flagged item + staging/policy constraint>`

12. **Continuity Entry/Exit Handoff & Open Items:**
    - **Entry Verified From:** `<SCN-### / Opening>`
    - **Exit Handoff To:** `<SCN-### / Ledger>` (`<Key state deltas>`)
    - **Open Assumptions / Blockers:** `<None | List ASSUMPTION / UNRESOLVED / BLOCKED items>`

