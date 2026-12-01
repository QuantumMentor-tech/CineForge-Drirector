# Production Profile Template: Standard

**Canonical Guidance:** [production-complexity-profiles.md](../../references/production-complexity-profiles.md) | [resource-architecture-and-routing.md](../../references/resource-architecture-and-routing.md)  
**Project Name:** `[PLACEHOLDER: Short Film / Drama Title]`  
**Revision / Date:** `[PLACEHOLDER: v0.1 / YYYY-MM-DD]`

---

## 1. Profile Name and Intended Use
- **Profile:** Standard Production Profile
- **Intended Use:** Short dramas, multi-scene cinematic shorts, or productions with recurring characters, locations, changing props, and interdependent shots.

## 2. Selection Conditions
- Multiple connected scenes or interdependent shots.
- Recurring characters, locations, or key props.
- Physical actions, prop handoffs, or state changes across cuts.

## 3. Required Deliverables
- [ ] Project Brief & Canon Status (`00-project-brief.md`)
- [ ] Screenplay (`01-screenplay.md`)
- [ ] Production Visual Style (`02-production-bible.md`)
- [ ] Character Bible (`03-character-bible.md`)
- [ ] World & Location Notes (`04-world-bible.md`)
- [ ] Asset Registry (`05-asset-registry.md`)
- [ ] Continuity Ledger (`06-continuity-ledger.md`)
- [ ] Scene Breakdown (`07-scene-breakdown.md`) & Numbered Shot List (`08-shot-list.md`)
- [ ] Google Flow Prompt Library (`09-flow-prompts.md`)

## 4. Optional Deliverables (Include Only When Needed)
- [ ] Revision Log (`10-revision-log.md`) — *Include if major script or asset revisions occur mid-production.*
- [ ] Post-Production Assembly & Audio Notes — *Include when editing/stitching generated clips.*

## 5. Character and Location Continuity Expectations
- Permanent character traits (`CHAR-###`) and location layouts (`LOC-###`, `ROOM-###`) are locked in their respective Bibles.
- Screen direction, eyelines, lighting direction, and costume consistency are tracked across scene cuts.

## 6. Asset Tracking Expectations
- Assign stable IDs (`CHAR-###`, `LOC-###`, `ROOM-###`, `PROP-###`, `VEH-###`, `ENV-###`).
- Separate static identity (Registry/Bibles) from dynamic state (Continuity Ledger).

## 7. Expected Scene and Shot Planning Depth
- Scene breakdown mapping beats and required assets per scene.
- Numbered shot list with shot size, angle, movement, performance, lighting, sound, and clip-duration budget.

## 8. Video-Prompt Requirements
- Self-contained, copyable per-shot prompts referencing active Asset IDs, opening state, action, ending state, and continuity constraints.
- Verify model capabilities (Ingredients, Frames, Audio, Duration) per R10 before assuming support.

## 9. Validation and Review Requirements
- Cross-check Shot List against Continuity Ledger handoffs (`previous.ending_state` → `next.opening_state`).
- Check Asset Registry IDs for conflicts or unapproved identity edits.

## 10. User Overrides
- **Requested Additions:** `[PLACEHOLDER: None]`
- **Requested Omissions:** `[PLACEHOLDER: None]`

## 11. Conditions Indicating Profile Upgrade
Upgrade to **Advanced Production Profile** (non-destructively) if:
- Project becomes serialized, feature-length, or ensemble-heavy.
- Complex architectural floorplans or multi-angle action choreography require spatial diagrams.
- Frequent canon revisions require formal change-impact tracing.

## 12. Sufficiency Checklist
- [ ] Every recurring character, location, and prop has a stable ID.
- [ ] Continuity handoffs exist for all consecutive continuous-time shots.
- [ ] Screenplay, Bibles, Shot List, and Prompts agree with zero contradictions.

