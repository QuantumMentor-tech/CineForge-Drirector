# Documentation Coverage Matrix

**Last Updated:** 2026-12-01  
**Validator:** `python scripts/validate_static_integrity.py`

| Topic | Required Content | Authoritative Resource | Validation Status |
| :--- | :--- | :--- | :--- |
| **Project Overview** | Purpose, intended users, repo map, limitations | [README.md](../README.md) | `Complete & Validated` (local links & static check `PASS`) |
| **Getting Started** | First-use guidance, workflow selection, synthetic examples | [GETTING_STARTED.md](GETTING_STARTED.md) | `Complete & Validated` *(Host-specific install deferred to Step 39)* |
| **Workflow Stages** | End-to-end Stages A–I inputs, outputs, and boundaries | [WORKFLOW_GUIDE.md](WORKFLOW_GUIDE.md) | `Complete & Validated` |
| **Canon Management** | Source ownership, identity vs. state, approvals, conflicts | [CANON_AND_SOURCE_OF_TRUTH.md](CANON_AND_SOURCE_OF_TRUTH.md) | `Complete & Validated` |
| **Continuity** | Global ledger, cross-clip handoffs, entry/exit contracts | [global-continuity-management-and-state-tracking.md](../references/global-continuity-management-and-state-tracking.md), [cross-clip-continuity-and-sequence-handoff.md](../references/cross-clip-continuity-and-sequence-handoff.md) | `Complete & Validated` |
| **Google Flow Prompting** | Prompt structure, Ingredients/Frames, capability honesty | [google-flow-prompt-engineering.md](../references/google-flow-prompt-engineering.md), [google-flow-capability-reference.md](../references/google-flow-capability-reference.md) | `Complete & Validated` *(Live tier UI `NEEDS_VERIFICATION`)* |
| **Development** | Safe maintenance, editing rules, extension workflow | [DEVELOPER_GUIDE.md](DEVELOPER_GUIDE.md) | `Complete & Validated` |
| **Testing** | Reproducible commands, result vocabulary, limitations | [TESTING_GUIDE.md](TESTING_GUIDE.md) | `Complete & Validated` (`4` suites executed `PASS`) |
| **Troubleshooting** | Symptoms, causes, diagnostics, safe recovery | [TROUBLESHOOTING.md](TROUBLESHOOTING.md) | `Complete & Validated` |
| **Navigation** | Task-organized links to all authoritative docs | [INDEX.md](INDEX.md) | `Complete & Validated` (`0` broken local links) |
| **Limitations & Licensing** | Verified gaps, AI/Flow boundaries, licensing review note | [README.md](../README.md), [STEP_37_QA_AUDIT_AND_EXIT_READINESS_REPORT.md](STEP_37_QA_AUDIT_AND_EXIT_READINESS_REPORT.md) | `Partially Documented` *(No `LICENSE` file in repo; Step 41 release notes pending)* |

