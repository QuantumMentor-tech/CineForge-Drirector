# Global Continuity Management and State Tracking

**Status:** Step 21 Deliverable (Phase 4/5 Bridge: Global Continuity System)  
**Last Updated:** 2026-12-01  
**Related References:** [production-asset-registry-and-identity-management.md](production-asset-registry-and-identity-management.md) | [location-bible-and-spatial-design.md](location-bible-and-spatial-design.md) | [character-bible-and-identity-management.md](character-bible-and-identity-management.md) | [world-bible-and-world-rules-management.md](world-bible-and-world-rules-management.md) | [creative-approval-and-canon-control.md](creative-approval-and-canon-control.md)  
**Templates:** [film-continuity-ledger.md](../templates/film-continuity-ledger.md) | [scene-continuity-handoff.md](../templates/scene-continuity-handoff.md) | [continuity-issue-report.md](../templates/continuity-issue-report.md)

---

## 1. Global Continuity Architecture & Source-of-Truth Authority

The continuity system tracks **evolving state, chronology, transitions, and handoffs** without duplicating canonical identity documents:
- **Project Continuity Ledger (`templates/film-continuity-ledger.md`):** Central inspectable log of meaningful state changes, chronology links, and cross-scene dependencies.
- **Scene Continuity Handoff (`templates/scene-continuity-handoff.md`):** Outgoing ending state → confirmed transitions → incoming starting requirements.
- **Continuity Issue Report (`templates/continuity-issue-report.md`):** Documents discrepancies, conflicting evidence, proposed repairs, and verification status without mutating canon automatically.
- **Domain Authority:** Character Bible (`CHAR-###` identity), Location Bible (`LOC-###` layout), Production Asset Registry (`PROP-###`/`VEH-###`/etc. identity), World Bible (`WR-###` rules), Approved Screenplay (story events/dialogue), Continuity Ledger (evolving physical/knowledge/access state), Creative Decision Record (approvals/supersession).

---

## 2. Core Data Model & Selective State Tracking

Reference entities by stable IDs (`CHAR-###`, `LOC-###`, `PROP-###`, `WR-###`) rather than duplicating descriptions. Track only state that changes meaningfully, affects later scenes, or carries continuity risk:
- **Character State:** Presence, location, physical condition/injuries, temporary appearance/disguise, clothing condition, carried objects, knowledge/secrets, immediate intentions.
- **Asset State:** Current location, current holder, condition/damage, configuration (open/closed, active/inactive, depleted), destroyed/lost/replaced status.
- **Location State:** Occupancy, temporal access (locked/unlocked), temporary weather/smoke/fog, damage/obstructions.
- **World-Rule State:** Active rule constraints or established exception conditions.

**Identity vs. State & Historical State:** Never let temporary state (wet clothes, disguise, mud) overwrite canonical identity. Keep **story chronology** separate from **presentation order** (flashbacks, nonlinear cuts, parallel action)—a flashback showing an undamaged room never overwrites its present-day damaged state. For unspecified time gaps, never invent unstated recoveries, relocations, or prop transfers.

---

## 3. State-Transition Model & Scene Opening/Ending Verification

- **Transition Fields:** `Entity` · `Prior state` · `Triggering event` · `Resulting state` · `Chronology ref` · `Source evidence` · `Persistence` *(temporary | continuing | permanent | unresolved)* · `Dependencies` · `Decision status`.
- **End-to-Start Verification:** Compare `previous_scene.ending_state` against `next_scene.opening_state`. Any difference must be (1) a supported on-screen/off-screen change, (2) an authorized permanent revision, (3) an established time gap, (4) a presentation-order jump, or (5) an unresolved continuity issue. Unrelated scenes need no forced handoff.

---

## 4. Twelve Global Continuity Invariants

1. **Identity:** Canonical traits stay fixed unless an authorized redesign occurs.
2. **State-Transition:** Meaningful changes need story evidence, authorization, or labeled `ASSUMPTION`.
3. **Persistence:** Persistent states (injuries, damage, locks, transfers) carry forward until changed.
4. **Chronology:** Respect story timeline regardless of nonlinear presentation.
5. **Knowledge:** Characters act/speak only from knowledge they have acquired (or deliberate deception/inference).
6. **Spatial:** Movement, access, and sightlines must respect Location Bible layout.
7. **Asset-Identity:** Assets never silently morph; holder/condition stay separate from identity.
8. **World-Rule:** Established rules cannot be bypassed without supported exception/revision.
9. **Approval:** Proposals never self-promote to approved canon.
10. **Evidence:** Never claim uninspected clips/files or unrun checks passed.
11. **Scope:** Keep continuity checks proportional to the requested scene/task.
12. **Intentional Ambiguity:** Never treat deliberate narrative mystery as an accidental error.

---

## 5. Conflict Classification, Repair & Shot/Clip Prep

### Severity Labels
`Critical continuity conflict` · `Major continuity conflict` · `Minor continuity conflict` · `Possible conflict` · `Unverified condition` · `No material conflict identified` *(scoped strictly to reviewed evidence)*.

### 12-Step Repair & Honest Reporting
Identify contradiction → check domain authority → check chronology/transitions → distinguish intentional/temporary/unauthorized → propose smallest safe repair → obtain approval if canon-affecting → update authorized accessible docs → flag unupdated downstream files honestly → recheck transitions → close only when verified.

**Shot & Clip Handoff Prep:** Expose position, facing direction, hand occupancy, prop location, physical condition, visible damage, and environmental state for future shot/clip planning—without implementing camera framing or Google Flow prompts here. Distinguish *issue identified* → *proposed* → *approved* → *updated* → *verified*.

