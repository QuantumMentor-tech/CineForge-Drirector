# Production Profile Template: Minimal

**Canonical Guidance:** [production-complexity-profiles.md](../../references/production-complexity-profiles.md) | [resource-architecture-and-routing.md](../../references/resource-architecture-and-routing.md)  
**Project Name:** `[PLACEHOLDER: Film or Scene Title]`  
**Revision / Date:** `[PLACEHOLDER: v0.1 / YYYY-MM-DD]`

---

## 1. Profile Name and Intended Use
- **Profile:** Minimal Production Profile
- **Intended Use:** Single scene, short visual concept, proof of concept, or 1–3 standalone Google Flow clips without recurring multi-scene continuity overhead.

## 2. Selection Conditions
- Single-location or simple setting.
- No recurring cast/props across multiple scenes.
- Minimal physical state changes across cuts.

## 3. Required Deliverables
- [ ] Lightweight Project & Scene Summary (`00-project-brief.md`)
- [ ] Inline Character & Environment Snapshot (inside brief)
- [ ] Brief Shot Plan (`08-shot-list.md` or inline)
- [ ] Copyable Google Flow Prompt(s) (`09-flow-prompts.md`)
- [ ] Basic Opening & Ending State Check (per clip)

## 4. Optional Deliverables (Include Only When Needed)
- [ ] Mini Screenplay (`01-screenplay.md`) — *Include if dialogue exceeds a few lines.*
- [ ] Lightweight Asset IDs (`CHAR-001`, `LOC-001`) — *Include if 2+ clips share the same character/prop.*

## 5. Character and Location Continuity Expectations
- Keep character appearance and setting consistent across any sequential clips via concise inline trait anchors.
- Do not create separate Character or World Bibles unless upgraded to Standard.

## 6. Asset Tracking Expectations
- No standalone Asset Registry required by default. Use inline labels if only 1–2 assets exist.

## 7. Expected Scene and Shot Planning Depth
- Short action plan with shot size, camera movement, lighting/mood, and clip-duration feasibility check.

## 8. Video-Prompt Requirements
- Individually copyable prompt blocks specifying subject, action, setting, camera, lighting, audio (if supported/verified), and start/end state cues.

## 9. Validation and Review Requirements
- Verify prompt action fits target clip duration.
- Verify start/end states align across consecutive clips.
- Verify no unapproved plot invention.

## 10. User Overrides
- **Requested Additions:** `[PLACEHOLDER: None / e.g., Add dialogue screenplay]`
- **Requested Omissions:** `[PLACEHOLDER: None]`

## 11. Conditions Indicating Profile Upgrade
Upgrade to **Standard Production Profile** (non-destructively) if:
- Project expands beyond 1 scene or 3+ interdependent clips.
- Characters or props recur across separate locations or times of day.
- Injuries, damage, or costume/prop transfers must persist across cuts.

## 12. Sufficiency Checklist
- [ ] All user-requested outputs are covered without over-documenting.
- [ ] Approved canon is separated from AI suggestions.
- [ ] Prompts are copy-ready and duration-realistic.

