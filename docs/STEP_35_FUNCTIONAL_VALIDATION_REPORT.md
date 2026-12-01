# Step 35 Functional Workflow & Contract Validation Report

**Date:** 2026-12-01  
**Scope:** Functional Workflow Testing, Input/Output Contract Validation, and State-Transition Verification (Step 35)  
**Commands:**
- `python -m unittest discover -s tests/functional -p "test_*.py" -v`
- `python scripts/validate_static_integrity.py`

---

## 1. Test Layer Separation

| Category | Authored | Executed | Passed | Failed | Blocked | Not Run | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Executable Functional Contract Tests (`test_functional_contracts.py`)** | 6 test methods | 6 | 6 | 0 | 0 | 0 | Deterministic checks on schema enums, legal/illegal state transitions, readiness invariants, fixture traceability, and output template contracts. |
| **Static Integrity Regression (`validate_static_integrity.py`)** | 7 layers | 7 layers | 6 layers | 0 | 0 | 1 (`External URLs`) | `30` fixture files, `890` cases, `110` MD files, `0` failures, `0` warnings. |
| **Declarative LLM / Human Evaluation Cases (`functional-workflow-cases.json`)** | 38 scenarios (`fwc-01`–`fwc-38`) | 0 (live LLM) | 0 | 0 | 0 | 38 (`NOT RUN` in live LLM) | Structural contract & traceability verified; live LLM behavioral execution deferred to Step 37 / live harness. |

## 2. Unexecuted Checks & Limitations
- **Live LLM Behavioral Execution (`NOT RUN`):** `fwc-01`–`fwc-38` are authored and contract-verified, but live model routing, creative prose quality, and interactive approval prompts cannot be executed without an active LLM evaluation harness.
- **Deferred Work:** Step 36 worked reference examples and Step 37 full regression & contradiction audit remain out of scope.

