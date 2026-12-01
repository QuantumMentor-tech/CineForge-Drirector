# Troubleshooting Guide

Evidence-based diagnosis and safe recovery for common workflow and validation issues.

| Symptom | Likely Cause | Diagnostic Command / Resource | Safe Resolution | When to Stop |
| :--- | :--- | :--- | :--- | :--- |
| **Broken link in `validate_static_integrity.py`** | Renamed or missing `references/`, `templates/`, or `docs/` target | `python scripts/validate_static_integrity.py` | Fix the relative path if the target is uniquely established | Stop if target file is genuinely missing and requires new authoring |
| **Schema or `SKILL.md` frontmatter failure** | Invalid `name` pattern, missing `description`, or `>= 500` lines | `python scripts/validate_static_integrity.py` | Restore `agentskills.io` frontmatter format; move bulk detail to `references/` | Stop if change alters skill identity or scope |
| **State transition rejected (`BLOCKED` -> `COMPLETE`)** | Unresolved `outstanding_blockers` or missing user approval | [functional-workflow-testing-and-contract-validation.md](../references/functional-workflow-testing-and-contract-validation.md) | Resolve blockers or obtain explicit user approval first | Never bypass approval gates or delete blockers without evidence |
| **Conflicting character or location canon** | Working prompt or downstream draft contradicts `APPROVED` bible | [CANON_AND_SOURCE_OF_TRUTH.md](CANON_AND_SOURCE_OF_TRUTH.md) | Surface both sources to user and mark downstream record `BLOCKED` | Never silently overwrite `APPROVED` canon |
| **Unverified Google Flow feature** | Offline mode or model/tier-dependent control | [google-flow-capability-reference.md](../references/google-flow-capability-reference.md) | Use model-neutral prompt; mark UI settings `NEEDS_VERIFICATION` | Never fabricate durations, resolutions, or API support |
| **Generated clip contradicts story or continuity** | Model drift or missing Ingredient reference | [generated-clip-review-and-candidate-evaluation.md](../references/generated-clip-review-and-candidate-evaluation.md) | Log discrepancy in `REV-###`; revise prompt or attach ref for new `RUN-###` | Never alter screenplay/Continuity Ledger to match a flawed clip |

For defect reporting, include: Test/Issue ID, affected requirement (`CFR-###`), exact command/input, observed vs. expected output, and evidence provenance.

