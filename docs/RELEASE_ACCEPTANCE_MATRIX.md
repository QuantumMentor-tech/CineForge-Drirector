# Release Acceptance Matrix (`0.1.0-rc1`)

This matrix maps every release gate for **CineForge Director** (`0.1.0-rc1`, `SKILL.md` `metadata.version: "0.1.0"`) to observed verification evidence. Step 41 is an audit and acceptance gate on the Step 40 release candidate (`release/candidates/cineforge-director-0.1.0-rc1.zip`) and does **not** execute Step 42 publication.

## 1. Gate Classification Legend

- **PASS**: Verified directly in this audit with zero failures.
- **WARNING**: Verified, with a non-crash finding or missing optional/governance artifact that blocks unconditional external release.
- **NOT RUN**: Requires external runtime/credentials/UI (e.g., live LLM host import, live Google Flow web UI, or third-party `jsonschema` package) not executed in this offline environment.

## 2. Mandatory Release Gates

| Gate ID | Gate Name | Requirement / Scope | Status | Observed Evidence |
| :--- | :--- | :--- | :--- | :--- |
| `RAG-01` | Release Candidate Integrity & Hash Verification | `0.1.0-rc1` ZIP and JSON metadata match manifest (`173` files, `1,173,211` bytes, deterministic timestamp) | **PASS** | `python scripts/package_tool.py --validate --verify-rc --rc-version 0.1.0-rc1` -> `PACKAGE_VALIDATION_FAILURES: 0`, `RC_VERIFICATION_FAILURES: 0`; `sha256=9e9c12313f90f9b34e1e58fbb639db03f4fadad2c0a0c6c332fe75540ea87296` |
| `RAG-02` | Clean-Environment Extracted Candidate Execution | Extracted `0.1.0-rc1` archive runs static, functional, integration, and adversarial checks in an isolated temp directory without source workspace dependencies | **PASS** | Extracted `173` files (`SKILL.md=True`, `README.md=True`); `validate_static_integrity.py` (`FAILURES: 0`, `WARNINGS: 0`), `tests/functional` (`6/6`), `tests/integration` (`5/5`), `tests/adversarial` (`5/5`) |
| `RAG-03` | Static Integrity, Schema & Traceability Audit | Schemas, Markdown links, fixtures (`1,019` cases across `35` files), and requirements (`14/14`) pass validation | **PASS** | `python scripts/validate_static_integrity.py` -> `SCHEMAS_VALIDATED: 2`, `MARKDOWN_FILES_CHECKED: 125`, `FIXTURE_FILES_CHECKED: 35`, `TOTAL_FIXTURE_CASES: 1019`, `REQUIREMENTS_MAPPED: 14/14`, `WARNINGS: 0`, `FAILURES: 0` |
| `RAG-04` | Functional Workflow & State-Transition Contracts | State-machine transitions, readiness-blocker enforcement, and key output template contracts pass | **PASS** | `python -m unittest discover -s tests/functional -p "test_*.py" -v` -> `6/6` OK |
| `RAG-05` | End-to-End Pipeline Integration & Handoff Consistency | Cross-stage pipeline consistency, revision propagation, and negative handoff rejection pass | **PASS** | `python -m unittest discover -s tests/integration -p "test_*.py" -v` -> `5/5` OK |
| `RAG-06` | Adversarial Robustness & Truthful Status Enforcement | Prompt-injection resistance, ID-based character disambiguation, and unsupported/incomplete status rejection pass | **PASS** | `python -m unittest discover -s tests/adversarial -p "test_*.py" -v` -> `5/5` OK |
| `RAG-07` | Packaging & Manifest Reproducibility Tests | Packaging unit tests confirm deterministic manifest and reproducible archive behavior | **PASS** | `python -m unittest discover -s tests/packaging -p "test_*.py" -v` -> `7/7` OK |

## 3. Conditional & Governance Gates

| Gate ID | Gate Name | Requirement / Scope | Status | Observed Evidence & Condition |
| :--- | :--- | :--- | :--- | :--- |
| `CAG-01` | Distribution Licensing Clarity | Repository includes an explicit `LICENSE` file matching distribution intent | **WARNING** | `package_tool.py --validate` reports `WARN: No LICENSE file present in repository`. **Condition:** Add a `LICENSE` file (or explicit license terms) before Step 42 external distribution. |
| `CAG-02` | External Environment & Live Host Disclosure | Live LLM behavioral evaluation (`CFR-002`/`CFR-003`), live AI-host import, and live Google Flow UI traits are explicitly disclosed as unverified offline | **NOT RUN** | Offline environment has no live LLM runtime, AI-host skill loader, or live Google Flow browser session. **Condition:** Disclose `NOT RUN` status in release notes and audit report. |

## 4. Informational Gates

| Gate ID | Gate Name | Requirement / Scope | Status | Observed Evidence |
| :--- | :--- | :--- | :--- | :--- |
| `IAG-01` | External URL Reachability | `3` external URLs referenced in docs | **NOT RUN** | `validate_static_integrity.py` reports `EXTERNAL_URLS_NOT_RUN_OFFLINE: 3` |
| `IAG-02` | Third-Party JSON Schema Validator (`jsonschema`) | Optional external Draft 2020-12 validator package | **NOT RUN** | Python stdlib deterministic checks used instead (`jsonschema` and `PyYAML` not installed in Python `3.15.2` environment) |
| `IAG-03` | Post-RC Audit Documentation Scope | Step 41 audit documents (`RELEASE_ACCEPTANCE_MATRIX.md`, `RELEASE_NOTES.md`, `STEP_41_RELEASE_AUDIT_REPORT.md`) added after `0.1.0-rc1` build | **PASS** | Step 40 `0.1.0-rc1` remains unmodified (`173` files); Step 41 docs are recorded in source docs for Step 42 sign-off and any final rebuild. |

