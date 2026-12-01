# Character Visual Design, Appearance Specification, and Reference Management

**Status:** Step 17 Deliverable (Phase 4: Production Bible & Asset Design)  
**Last Updated:** 2026-12-01  
**Related References:** [character-bible-and-identity-management.md](character-bible-and-identity-management.md) | [creative-approval-and-canon-control.md](creative-approval-and-canon-control.md) | [capability-detection-and-fallback.md](capability-detection-and-fallback.md) | [operating-modes.md](operating-modes.md)  
**Templates:** [character-visual-design-brief.md](../templates/character-visual-design-brief.md) | [character-reference-sheet-specification.md](../templates/character-reference-sheet-specification.md)

---

## 1. Visual Character Design Model

- **Canonical Visual Identity:** Stable, approved traits that make a character recognizable (age range, facial structure, eyes, hair, skin/surface, permanent markings/scars, body proportions/silhouette, nonhuman anatomy, canonical style). *Never invent exact measurements, scars, or colors merely to pad a prompt.*
- **Identity vs. Aesthetic Interpretation:** Separate *who the character looks like* (e.g., narrow face, canonical hairstyle) from *rendering/environmental depiction* (lighting, shading, realism vs. animation style, camera perspective, wind/rain).
- **Style Flexibility:** Support photorealism, stylized realism, 2D/3D animation, graphic-novel, painterly, stop-motion, or hybrid styles—never impose photorealism by default.

---

## 2. Canonical Trait Classification (7 Levels)

1. **`CANONICAL_TRAIT`:** Explicitly established by user or authoritative Character Bible.
2. **`APPROVED_DESIGN_CHOICE`:** Visual direction/palette/silhouette explicitly approved during design.
3. **`PROPOSED_DESIGN_CHOICE`:** Suggested visual detail awaiting user approval (never silently canonized).
4. **`ASSUMED_DESIGN_DETAIL`:** Reversible temporary choice where creative elaboration is permitted and non-conflicting.
5. **`UNRESOLVED_VISUAL_DETAIL`:** Material unknown (e.g., unspecified eye color when exact matching is required).
6. **`TEMPORARY_APPEARANCE_STATE`:** Scene-specific condition (wet hair, dirt, bruising, disguise, clothing damage).
7. **`SUPERSEDED_DESIGN_CHOICE`:** Former design replaced via authorized revision.

---

## 3. Visual Trait Extraction (7 Stages)

1. Locate authoritative Character Bible record and approved visual refs *(never claim to have inspected unavailable images)*.
2. Extract explicit visual facts separately from psychology, dialogue, and temporary scene state.
3. Prioritize recognition-critical features *(do not invent artificial scars/accessories)*.
4. Identify missing traits that matter to the requested output depth.
5. Separate established traits, approved choices, assumptions, and unresolved details.
6. Draft concise, consistent design brief.
7. Validate against Character Bible to prevent silent canon drift.

---

## 4. Character Reference-Sheet Framework

Select depth proportionally (`Basic`, `Standard`, `Advanced`):
- **Basic:** Canonical appearance summary, 1 primary view, defining traits, style note, unresolved items.
- **Standard:** Primary/front, three-quarter, side (as needed), full-body, head/face detail, targeted expressions, silhouette/proportions, palette/style.
- **Advanced:** Multi-angle turnaround (front/side/back), close-ups, broader purposeful expressions, specialized anatomy, approved variants/damage refs, comparative scale.

**Sheet Rules:** Perspective may alter apparent angle, never anatomy/identity. Expressions shift temporary facial state without altering canonical bone structure. Reference-sheet wardrobe does not automatically lock one outfit across all scenes. Never invent numerical height/body measurements.

---

## 5. Reference-Image Authority & Visual Consistency Validation

### Authority Scopes
- **Approved Reference:** Authoritative only within its documented scope (e.g., face ref ≠ wardrobe ref).
- **Supporting Reference:** Pose/fabric/color aid; cannot override canonical identity.
- **Proposed Visual / Temporary Reference:** Never treat polished drafts or scene-state images (mud/disguise) as permanent redesigns.
- **Conflicting References:** Compare scopes and approvals; separate angle/lighting/temporary state from real identity contradictions; never pick the newest or prettiest image blindly.

### Visual Consistency Checklist (Qualitative Only)
Compare only observable traits against accessible references (never fabricate biometric/percentage similarity scores):
- **Critical mismatch** · **Major mismatch** · **Minor mismatch** · **Unverified** · **No material mismatch identified** *(applies only to inspected traits)*.
Recommend narrow corrections (adjust candidate image vs. authorized canon update) without silently mutating canon to match a flawed image.

---

## 6. Stable Visual-Description Construction & Revisions

- Lead with recognition-critical canonical traits; separate static identity from scene-specific clothing/pose/mood.
- Preserve consistent identifying terminology across downstream outputs (avoid synonym drift).
- List explicit drift prohibitions grounded in the Character Bible (e.g., *"keep short silver hair; preserve left-cheek scar"*).
- **Capability Honesty:** Specifying a visual brief or reference sheet is **not** generating or inspecting an image (`capability-detection-and-fallback.md`).

