# World Bible, Setting Canon, and World-Rules Management

**Status:** Step 18 Deliverable (Phase 4: Production Bible & Asset Design)  
**Last Updated:** 2026-12-01  
**Related References:** [character-bible-and-identity-management.md](character-bible-and-identity-management.md) | [creative-approval-and-canon-control.md](creative-approval-and-canon-control.md) | [production-complexity-profiles.md](production-complexity-profiles.md) | [capability-detection-and-fallback.md](capability-detection-and-fallback.md)  
**Templates:** [film-world-bible.md](../templates/film-world-bible.md) | [world-rule-record.md](../templates/world-rule-record.md)

---

## 1. World Bible Architecture & Boundaries

Document only what matters to the film's story, visual identity, and cross-scene consistency—never build an encyclopedia for its own sake:
- **Master World Bible (`templates/film-world-bible.md`):** World identity, reality model, period/broad setting, core facts, rule index, constraints, approved exceptions, and open questions.
- **Individual World-Rule Records (`templates/world-rule-record.md`):** Use `WR-###` IDs only when cross-referencing justifies them; simple realistic films need only a few concise rules.
- **Layer Boundaries:** Character identity → Character Bible; general world rules/setting canon → World Bible; specific places/layouts → Location refs; asset relationships → Asset Registry; time-dependent state → Continuity Ledger; story events → Approved Screenplay.

---

## 2. World-Identity Model & Rule Categories

### World Identity
- **World Premise & Reality Model:** Real-world, historical, alternate history, speculative, sci-fi, supernatural, stylized, or documentary. *Never decide arbitrarily whether an ambiguous event is supernatural or psychological if that ambiguity is intentional.*
- **Proportional Scope:** A single-building drama does not need a fictional country's political history.

### Ten Optional Rule Categories (Use Only What Applies)
1. **Physical & Environmental** (gravity, climate, hazards, travel/survival limits)
2. **Technology** (what devices can vs. cannot do, costs, failure modes—no sudden plot-convenient upgrades)
3. **Magic & Supernatural** (who, limits, costs, persistence—preserve deliberate mystery)
4. **Social & Cultural** (norms, taboos, etiquette—no stereotypes or treating cultures as monoliths)
5. **Political & Institutional** (authority, access, enforcement—only where story-relevant)
6. **Biological & Species** (species-wide traits vs. individual character traits)
7. **Temporal & Historical** (era, calendar, alternate-history divergence—chronology ≠ presentation order)
8. **Economic & Resource** (scarcity, trade—only if relevant)
9. **Information & Communication** (who can learn/transmit what and how fast)
10. **Aesthetic & Genre Conventions** (high-level visual/reality rules; keep shot/lens specs in cinematography)

---

## 3. World Facts, Rules, Conventions, Assumptions & Exceptions

- **World Fact:** Established condition/property (e.g., *"prolonged seasonal darkness"*).
- **World Rule:** Governing constraint/principle (e.g., *"solar grid cannot power sector B during darkness"* — only if causal system is established).
- **World Convention:** Recurring social/practical pattern (not automatically an exceptionless law).
- **World Assumption:** Temporary reversible working choice where permitted.
- **World Exception:** Explicitly approved departure from a rule—*never invent exceptions solely to escape a plot corner.*

*Rule:* Distinguish a **character violating a rule** (e.g., breaking a law or taboo) from **the world rule itself changing**.

---

## 4. Consistency Review, Contradictions, and Research Integrity

### Consistency Review (10 Steps)
1. Identify established rule/fact → 2. Identify conflicting detail → 3. Compare scopes → 4. Classify (contradiction, approved exception, misunderstanding, temporary state, or unresolved) → 5. Check for supersession → 6. Resolve if domain authority is clear → 7. Otherwise flag and ask user → 8. Update accessible authorized docs → 9. Flag downstream impacts → 10. Report exact changes made.

### Qualitative Severity Labels
`Critical contradiction` · `Major inconsistency` · `Minor inconsistency` · `Possible inconsistency` · `Unverified` · `No material contradiction identified` *(applies only to reviewed material)*.

### Research & Reality Rules
- **Fictional Canon:** Never present invented science/history as real-world fact.
- **Real-World Settings:** Verify period/legal/scientific facts via research when available and needed; otherwise disclose uncertainty honestly (no fake citations or confidence percentages).
- **Alternate History:** Separate real history, deliberate divergence, and inferred consequences—never overwrite the user's divergence.
- **Proportional Depth (`minimal` / `standard` / `advanced`):** Scale World Bible depth to project needs (`production-complexity-profiles.md`), and load this reference only for world-building, rule consistency, or setting checks.

