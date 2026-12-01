# Cinematic Scene Breakdown and Production-Ready Scene Planning

## 1. Purpose and Scope Boundary

This reference defines the authoritative framework for translating approved (or explicitly working-draft) screenplay material into structured, production-ready scene plans inside **CineForge Director**.

**What this framework does:**
- Assigns and preserves stable scene identifiers (`SCN-###`) across script revisions.
- Executes a repeatable 14-step scene-analysis workflow for single scenes, selected sequences, or full screenplays.
- Binds each scene to canonical records in the Character Bible, Location Bible, World Bible, Production Asset Registry, and Global Continuity Ledger.
- Surfaces dramatic beats, spatial zones, staging/blocking foundations, production needs, and safety/policy flags.
- Classifies scene readiness (`Ready`, `Ready with assumptions`, `Blocked or awaiting approval`) alongside the 7 canonical workflow statuses.
- Produces compact, self-contained **Scene Production Briefs** for downstream cinematography and prompt-authoring stages.

**Strict scope boundary (Step 22):**
- This framework **stops before** full shot-by-shot cinematography design (camera angles, lens tables, shot lists) and **stops before** Google Flow video prompt generation. Those belong to later specialist steps.
- When screenplay text, character canon, location canon, or continuity state is missing or contradictory, surface the gap explicitly rather than silently inventing permanent canon.

---

## 2. Operating Mode & Cross-Reference Routing

- **Primary Operating Mode:** `SCENE_AND_SHOT_PLANNING` (see [operating-modes.md](operating-modes.md)).
- **Upstream & Peer References (Load Selectively on Demand):**
  - Screenplay structure and scene prose: [screenplay-drafting-and-formatting.md](screenplay-drafting-and-formatting.md)
  - Character canon & visual specs: [character-bible-and-identity-management.md](character-bible-and-identity-management.md), [character-visual-design-and-reference-management.md](character-visual-design-and-reference-management.md)
  - World rules & setting canon: [world-bible-and-world-rules-management.md](world-bible-and-world-rules-management.md)
  - Location canon & spatial layout: [location-bible-and-spatial-design.md](location-bible-and-spatial-design.md)
  - Production assets & props: [production-asset-registry-and-identity-management.md](production-asset-registry-and-identity-management.md)
  - Continuity ledger & handoffs: [global-continuity-management-and-state-tracking.md](global-continuity-management-and-state-tracking.md)
  - Creative authority & approval gates: [creative-approval-and-canon-control.md](creative-approval-and-canon-control.md)
  - Complexity tiers & batching: [production-complexity-profiles.md](production-complexity-profiles.md)

**Escalation / Handoff Triggers:**
- If the scene's dramatic premise or dialogue is unformed or contradictory -> recommend `SCREENPLAY_REVISION`.
- If a required character, location, or hero asset lacks canonical identity -> flag as `UNRESOLVED` / `BLOCKED` or offer `PRODUCTION_DESIGN` intake.
- If entry state conflicts with prior scene exit state -> log conflict and route/escalate to `CONTINUITY_REPAIR`.

---

## 3. Scene Identification (`SCN-###`) and Reconciliation Rules

Every dramatic scene tracked for production planning receives a **permanent, zero-padded canonical identifier**: `SCN-001`, `SCN-002`, `SCN-003`, etc. (Note: legacy `SC-##` references from early drafts normalize to `SCN-###` upon breakdown intake.)

### 3.1 Stability Principle
- `SCN-###` identifies the **dramatic unit**, not its temporary script page or sequence number.
- Display order (`order_index`, e.g., `1`, `2`, `3` or `Act I / Seq 2 / #4`) is tracked separately from `SCN-###` so reordering scenes never forces cascading ID rewrites across continuity ledgers or briefs.

### 3.2 Reconciliation Rules on Script Changes
1. **Insert New Scene:** Mint the next unused `SCN-###` (never reuse a retired ID). Place it at the new `order_index` and update adjacent continuity handoff links.
2. **Reorder Scene:** Keep the existing `SCN-###` unchanged; update `order_index` and mark adjacent continuity handoffs for re-verification (`NEEDS_INPUT` or `BLOCKED` if entry/exit states now clash).
3. **Split Scene (`SCN-004` -> `SCN-004A` / new IDs):**
   - Retire `SCN-004` as `SUPERSEDED` (never delete its audit trail) **or** retain `SCN-004` for the primary dramatic core and mint a new `SCN-###` for the split-off unit.
   - Record `lineage: { split_from: "SCN-004" }` on the resulting scene(s) and `superseded_by` on the retired record if replaced.
4. **Merge Scenes (`SCN-005` + `SCN-006`):**
   - Either keep the primary surviving ID (`SCN-005`) and mark `SCN-006` as `SUPERSEDED` (`merged_into: "SCN-005"`), or mint a new `SCN-###` with `merged_from: ["SCN-005", "SCN-006"]` and mark both prior IDs `SUPERSEDED`.
   - Reconcile combined character roster, asset list, and exit state.
5. **Delete / Cut Scene:** Mark status `SKIPPED` (if temporarily omitted) or `SUPERSEDED` / `REJECTED` (if permanently cut), preserving its ID as retired so no downstream reference silently points to a different scene.

---

## 4. The 14-Step Scene-Analysis Workflow

Execute these 14 steps in order for each scene (scaling detail to the project's Complexity Profile: Tier S, M, or L):

1. **Screenplay & Canon Intake Check:** Verify whether the source scene is `APPROVED`, `PROPOSED` (working draft), or `SOURCE-DERIVED` from an outline. Record provenance labels.
2. **Scene ID Assignment & Order Reconciliation:** Assign or confirm `SCN-###`, `order_index`, act/sequence placement, and any split/merge/reorder lineage.
3. **Slugline, Time-of-Day & Temporal Placement:** Parse `INT./EXT.`, setting, time of day, elapsed story time since the previous scene, and weather/seasonal context.
4. **Dramatic Objective, Conflict, Stakes & Beat Breakdown:** Identify the scene's dramatic purpose, POV/focus character, inciting beat, turning point/escalation, and scene outcome. Break the scene into numbered **Dramatic Beats** (`B1`, `B2`, ...), each with action/dialogue essence and emotional shift.
5. **Entry State & Continuity Handoff Verification:** Pull the incoming state from the Global Continuity Ledger (`global-continuity-management-and-state-tracking.md`)—who arrives, from where, wearing what, carrying what, in what physical/emotional condition, and knowing what. Flag any mismatch with the script.
6. **Character Roster, Blocking & Emotional Arc:** List every speaking, active, and background character (`CHAR-###` + `GROUP-###`). Define entry/exit positions, key spatial movements (blocking intent, not camera shots), and emotional trajectory.
7. **Location & Spatial Zone Mapping:** Bind the scene to `LOC-###`. Identify active sub-zones (e.g., doorway, counter, stairwell), entry/exit portals, sightlines, and practical spatial constraints.
8. **Production Asset & Prop Allocation:** Bind all required assets (`PROP-###`, `VEH-###`, `WARD-###`, `ACC-###`, `SET-###`, `ENV-###`, `DEV-###`). Distinguish hero/story-critical items from background dressing, and note state changes (e.g., intact -> shattered, holstered -> drawn).
9. **World-Rule & Tone Compliance Check:** Cross-check against active `WR-###` rules (physics, technology, magic, social/legal constraints, era accuracy) and visual/tonal guardrails.
10. **Production Needs (Lighting, Sound, Atmosphere, VFX/SFX):** Document practical production requirements: lighting motivation & time-of-day cues, key diegetic/ambient sound cues, atmospheric effects (rain, smoke, dust), and practical/VFX/SFX flags—without writing camera shot lists or Flow prompts.
11. **Safety, Policy & Content-Boundary Screening:** Flag stunts, pyrotechnics, weapons, vehicles, minors, animals, hazardous environments, or sensitive/restricted content requiring careful staging, off-screen implication, or policy review.
12. **Exit State & Downstream Handoff Preparation:** Record what permanently or temporarily changes by scene end (character condition, wardrobe/prop state, knowledge gained, location damage) and emit the Handoff State to the Continuity Ledger.
13. **Readiness Classification:** Assign both the canonical **Workflow Status** and the **Production Readiness Tier** (Section 6). List all assumptions and blockers explicitly.
14. **Compact Scene Production Brief & Approval Gate:** Emit the 12-item `Scene Production Brief` (`templates/scene-production-brief.md`) for downstream use, and pause at the approval gate if canon-affecting assumptions or `AWAITING_APPROVAL` items require user sign-off.

---

## 5. Canon Integration & Missing-Information Policy

- **Never invent silent permanent canon:** If a scene introduces an uncatalogued character, location, or hero prop, label it `PROPOSED` or `ASSUMPTION` and list it in the **Missing Canon / Open Questions** block.
- **Evidence Hierarchy:**
  1. `USER-PROVIDED` / `APPROVED` canonical bibles, registries, and approved script pages.
  2. `SOURCE-DERIVED` facts directly stated in the working script or outline.
  3. `PROPOSED` / `ASSUMPTION` staging details inferred to make the scene playable (must be flagged for review).
- **Continuity Conflict Rule:** If a scene's script text contradicts an `APPROVED` bible record or prior scene's Handoff State (e.g., a broken prop appears intact without repair), do **not** silently overwrite either source. Mark readiness `Blocked or awaiting approval` (or `Ready with assumptions` only if non-blocking and user-authorized) and log the conflict for `CONTINUITY_REPAIR` or `SCREENPLAY_REVISION`.

---

## 6. Workflow Status and Readiness Classification

Every scene breakdown carries two complementary indicators:

### 6.1 Canonical Workflow Status (7 Values)
- `NOT_STARTED`: Scene identified in script/outline; breakdown not yet begun.
- `IN_PROGRESS`: Analysis underway.
- `NEEDS_INPUT`: Missing user creative choice or unresolvable script ambiguity.
- `AWAITING_APPROVAL`: Breakdown complete with `PROPOSED` elements or assumptions awaiting user sign-off.
- `BLOCKED`: Hard dependency failure (missing script scene, unresolved continuity contradiction, missing mandatory canon, or unaddressed safety/policy block).
- `COMPLETE`: Breakdown verified, canon-aligned, and approved for downstream planning.
- `SKIPPED`: Scene omitted/deferred by user decision.

### 6.2 Production Readiness Tier (3 Values)
1. **`Ready`**: All required canon (`CHAR-###`, `LOC-###`, `PROP-###`, `WR-###`), entry/exit continuity, and safety checks are verified with zero unresolved blockers. Safe for Step 23+ shot planning.
2. **`Ready with assumptions`**: Dramatic structure and core staging are clear, but minor non-blocking details (e.g., secondary wardrobe color, ambient sound texture, minor background prop) are marked `ASSUMPTION` / `PROPOSED`. Downstream steps may proceed provisionally while assumptions remain visible for confirmation.
3. **`Blocked or awaiting approval`**: Hard canon conflict, missing screenplay content, unresolved safety/policy flag, missing mandatory character/location identity, or unapproved major creative invention prevents safe downstream shot planning.

---

## 7. Context Management & Batching Rules

Large screenplays (feature films, multi-episode series, Tier L productions) exceed single-turn context budgets if processed monolithically.

- **Tier S (Short / Micro-film, 1–10 scenes):** Process all scenes in a single Film Scene Breakdown (`templates/film-scene-breakdown.md`) plus per-scene briefs.
- **Tier M (Medium / Short Feature, 11–35 scenes):** Process by **Sequence or Act batches** (5–10 scenes per batch). Maintain a master Scene Index table and emit individual `Scene Production Brief` records per scene.
- **Tier L (Feature / Series, 36+ scenes):**
  1. Build the **Master Scene Index** first (IDs, sluglines, order, status, readiness).
  2. Batch detailed 14-step breakdowns by **Sequence** (4–8 scenes per batch), loading only the `CHAR-###`, `LOC-###`, `PROP-###`, `WR-###`, and Continuity Ledger entries active in that batch.
  3. Downstream Step 23+ workflows consume the compact **Scene Production Brief** (`templates/scene-production-brief.md`) rather than reloading the full screenplay and full bibles.

