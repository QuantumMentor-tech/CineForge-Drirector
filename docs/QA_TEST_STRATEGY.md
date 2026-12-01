# CineForge Director QA Test Strategy

**Status:** Step 33 Deliverable  
**Last Updated:** 2026-12-01  
**Methodology Reference:** [qa-strategy-and-evaluation-methodology.md](../references/qa-strategy-and-evaluation-methodology.md)

---

## 1. Objectives & Scope
- Establish a requirements-based, risk-prioritized QA foundation covering `CFR-001` through `CFR-014` across all implemented workflow stages (Steps 1–32).
- Keep QA documentation and test fixtures separate from everyday creative execution in `SKILL.md`.
- **Out of Scope in Step 33:** Executing the full Step 34–37 QA campaign or modifying earlier workflow logic to artificially pass tests.

## 2. Test-Design Categories
1. **Positive:** Complete briefs, approved scripts, valid shot/prompt/handoff/editorial/audio/look chains.
2. **Negative:** Missing records, conflicting canon, unknown asset IDs, unsupported platform settings, superseded revisions.
3. **Boundary:** Micro-scenes (`minimal`) vs. feature batches (`advanced`), single shot vs. multi-clip, zero generated videos, non-linear chronology, wording vs. story revisions.
4. **Adversarial:** Embedded prompt-injection overrides in imported scripts/manifests, attempts to fabricate files/execution/approvals, composite scores hiding critical failures.
5. **Regression:** Re-checking previously validated static contracts (`SKILL.md` line count, JSON schemas, link integrity) and future behavioral baselines.

## 3. Staged QA Plan (Steps 33–37)
- **Step 33 (This Step):** Strategy, coverage matrix, evidence standard, and strategy-validation fixtures.
- **Steps 34–35:** Evaluation scenarios, adversarial cases, and repeatable QC checklist/tooling assessment.
- **Steps 36–37:** Worked reference examples (`minimal` / `standard`) and full regression & contradiction audit.

## 4. Coverage-Gap & Reporting Rules
Always distinguish: Requirements evaluated | Requirements without tests | Tests designed but `NOT RUN` | `BLOCKED` tests | Executed `FAIL` | Executed `PASS` | `WARNING` | Unverified platform claims. Never mark a requirement `Not applicable` without a documented reason.
