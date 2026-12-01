# Location Bible, Location Identity, and Spatial Design System

**Status:** Step 19 Deliverable (Phase 4: Production Bible & Asset Design)  
**Last Updated:** 2026-12-01  
**Related References:** [world-bible-and-world-rules-management.md](world-bible-and-world-rules-management.md) | [character-bible-and-identity-management.md](character-bible-and-identity-management.md) | [creative-approval-and-canon-control.md](creative-approval-and-canon-control.md) | [capability-detection-and-fallback.md](capability-detection-and-fallback.md)  
**Templates:** [film-location-bible.md](../templates/film-location-bible.md) | [location-design-record.md](../templates/location-design-record.md) | [location-layout-reference-specification.md](../templates/location-layout-reference-specification.md)

---

## 1. Location Bible Architecture & Boundaries

Scale documentation to production complexity (a one-scene café needs far less than a recurring multi-level facility):
- **Master Location Bible (`templates/film-location-bible.md`):** Concise index of `LOC-###` IDs, names, types, importance, record links, status, and open spatial questions. *Never paste full floor plans or scene-by-scene state logs here.*
- **Individual Location Design Record (`templates/location-design-record.md`):** Canonical identity, purpose, visual/architectural traits, spatial organization, and constraints for one place.
- **Location Layout Reference Spec (`templates/location-layout-reference-specification.md`):** Written spatial plan / sketch brief—never claims a floor plan or diagram already exists.
- **Layer Boundaries:** World Bible = world-wide rules; Location Bible = stable place identity/layout; Asset Registry = reusable props/vehicles; Continuity Ledger = time-dependent scene state/weather/damage; Shot Plans = camera framing.

---

## 2. Stable Location Identity, `LOC-###` IDs, and Versioning

- **Stable `LOC-###` IDs:** Assign one unique ID per distinct place (`LOC-001`, `LOC-002`...). Never recycle IDs, never create new IDs for different camera angles, preserve IDs across renames, and keep lookalike separate places distinct. Keep rooms inside the parent `LOC-###` record unless independent design/reuse justifies separate sublocation records. Never invent coordinates, street addresses, or floor numbers.
- **Identity vs. Scene Appearance:** Day/night, rain/fog/dust, lighting color cast, camera angle/perspective, seasonal shifts, and temporary crowds/furniture arrangements do **not** redefine canonical location identity.
- **Permanent Changes:** Authorized story damage/renovation (e.g., blown wall, sealed room) updates the location record for later scenes while preserving pre-change layout for earlier/flashback scenes.

---

## 3. Spatial-Layout, Architectural, and Story Model

- **Orientation:** Pick one consistent system (compass N/S/E/W, fixed Front/Rear/Left/Right, or diagram reference). *Never treat camera-relative left/right as permanent world directions.*
- **Connectivity & Adjacency:** Distinguish directly connected rooms, corridor-linked areas, mutually visible zones, and `UNRESOLVED` connectivity. *Never assume two rooms connect merely because a script cuts between them.*
- **Vertical Layout & Sightlines:** Track stairs, floors, balconies, and opaque barriers only where story-relevant—never invent exact dimensions or let characters see through opaque walls without an established explanation.
- **Movement & Access:** Location Bible records stable spatial possibility (corridors, stairs); Continuity Ledger tracks temporary locked doors or blockades.
- **Architecture, Materials & Environment:** Document real structure, materials, and normal climate rather than vague mood words alone. For real-world historical places, distinguish verified facts from production-design proposals.

---

## 4. Source-of-Truth, Reference Packages, and Consistency Review

- **Scoped References:** An exterior photo does not establish interior layout; one camera angle does not prove full room geometry. Never treat polished AI proposals as approved canon.
- **Conflicting Spatial Evidence:** Separate camera perspective or temporary state from real spatial contradictions; apply domain authority; never pick the newest or prettiest sketch blindly.
- **Reference Depth (`Basic` / `Standard` / `Advanced`):** Scale from 1 primary description/view (`Basic`) to exterior+interior+layout (`Standard`) to multi-view/zone/vertical/sightline packages (`Advanced`).
- **Qualitative Visual Check:** Compare only observable traits against accessible references (never invent similarity percentages or verify unseen floor-plan areas).
- **Capability Honesty:** Specifying a layout or location record is **not** generating or inspecting an image/diagram (`capability-detection-and-fallback.md`). Load this reference only for location, spatial, or set-design tasks.

