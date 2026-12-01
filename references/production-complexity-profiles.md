# Production-Depth Profiles: Minimal, Standard, and Advanced

**Status:** Step 3 Deliverable  
**Last Updated:** 2026-11-30  
**Related Templates:**
- [minimal-production-profile.md](../templates/profiles/minimal-production-profile.md)
- [standard-production-profile.md](../templates/profiles/standard-production-profile.md)
- [advanced-production-profile.md](../templates/profiles/advanced-production-profile.md)

---

## 1. Skill Architecture Tier vs. Film Production-Depth Profile

- **Skill Architecture Tier (Layer A):** Governs how the CineForge Director *skill package* is structured (Tier 2: modular file-based skill).
- **Production-Depth Profile (Layer B):** Governs how much *film-production documentation* is generated for a specific user project (`Minimal`, `Standard`, or `Advanced`).

A user may override the recommended profile or toggle individual deliverables at any time.

---

## 2. The Three Production-Depth Profiles

### 2.1 Minimal Production Profile
- **Intended For:** Single scene, short visual concept, proof of concept, or 1–3 standalone clips.
- **Minimum Useful Deliverables:**
  - Concise concept/scene summary (`00-project-brief.md`, lightweight).
  - Essential character & environment descriptions (inline, no separate bibles unless recurring).
  - Short action plan / brief shot list.
  - Copyable Google Flow prompt(s).
  - Basic starting and ending state checks.
- **Guardrail:** Do **not** generate a full Asset Registry, World Bible, or extensive multi-document package by default.

### 2.2 Standard Production Profile
- **Intended For:** Short dramas, multi-scene cinematic shorts, or projects with recurring characters, changing props, physical action, or interdependent shots.
- **Typical Deliverables:**
  - Project Brief & Story Synopsis (`00-project-brief.md`)
  - Screenplay (`01-screenplay.md`)
  - Character Bible (`03-character-bible.md`) & World/Location Notes (`04-world-bible.md`)
  - Production Visual Style (`02-production-bible.md`)
  - Asset Registry (`05-asset-registry.md`)
  - Continuity Ledger (`06-continuity-ledger.md`)
  - Scene Breakdown (`07-scene-breakdown.md`) & Numbered Shot List (`08-shot-list.md`)
  - Individual Google Flow Prompts (`09-flow-prompts.md`)
  - Continuity review & assembly guidance.
- **Why Necessary:** Once characters recur across scenes or props/injuries change state across cuts, inline descriptions cause visual drift and continuity contradictions.

### 2.3 Advanced Production Profile
- **Intended For:** Complex short films, feature films, serialized narratives, ensemble casts, multiple locations, elaborate world-building, or heavy action sequences.
- **Expanded Deliverables (When Justified):**
  - Full Production Bible (`02-production-bible.md`) with style & reference-image mapping.
  - Expanded Character & World Bibles with architectural layouts / spatial diagrams.
  - Granular Asset Registry (permanent identity + state history).
  - Scene-by-scene continuity snapshots + explicit Opening/Action/Ending/Handoff states per clip.
  - Change-impact analysis & Revision Log (`10-revision-log.md`) when canon changes.
  - Detailed cinematography, lighting, and sound plans.
  - Versioned production documents and regression checks.
- **Guardrail:** Do not generate every possible document indiscriminately; every substantial artifact must serve an active production need.

---

## 3. Profile Selection & Upgrade Rules

Evaluate these factors when recommending a profile (use scene counts only as *illustrative heuristics*, never rigid universal rules):
1. **Scene Count & Interdependence:** Standalone scene → Minimal; connected multi-scene arc → Standard; multi-act/episodic → Advanced.
2. **Recurring Characters & Assets:** 1-off appearance → Minimal; recurring cast/props → Standard/Advanced.
3. **State Mutation Density:** Static clothing/props → Minimal; injuries, weather, prop transfers → Standard/Advanced.
4. **Spatial & Action Complexity:** Simple talking-head/establishing shot → Minimal; multi-angle action or 180-degree blocking → Standard/Advanced.
5. **Reference-Image Needs:** Single prompt → Minimal; multi-shot Ingredient/Frame mapping → Standard/Advanced.
6. **User Preference:** Always respect explicit user requests. If a user asks for Minimal on a complex film (or Advanced on a single scene), explain the trade-off once and honor their choice.

**Non-Destructive Upgrade Path:** If a Minimal project grows in scope, promote existing approved character/location notes into `03-character-bible.md` and `05-asset-registry.md` without discarding or altering approved canon.

