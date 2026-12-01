# CineForge Director Release Notes (`0.1.0-rc1`)

**Release Candidate:** `0.1.0-rc1`  
**Skill Metadata Version:** `0.1.0` (`SKILL.md`)  
**Google Flow Capability Baseline Date:** `2026-12-01`  
**Status:** Release Candidate Audited (Step 41) — **Not yet officially published (Step 42 pending)**

---

## 1. Overview

**CineForge Director** is a portable, offline-ready AI filmmaking and production-planning skill package (`cineforge-director`) designed to guide users from concept development and screenplay writing through canonical production-bible management, continuity supervision, scene/shot planning, Google Flow prompt engineering, generated-media tracking, editorial planning, sound design, visual finishing, and post-production handoff.

---

## 2. Verified Capabilities (`0.1.0-rc1`)

The following capabilities and contracts are packaged in `release/candidates/cineforge-director-0.1.0-rc1.zip` (`173` files, `1,173,211` bytes) and verified in both the source repository and an isolated extracted-archive environment:

- **Skill Entry Point & Workflows:** `SKILL.md` (`name: cineforge-director`, `metadata.version: "0.1.0"`) and supporting reference/workflow guides (`125` Markdown files checked with `0` broken internal links).
- **Schema & Static Integrity:** `2` JSON schemas validated (`0` failures, `0` warnings) and `14/14` documented requirements mapped to verification artifacts.
- **Test & Fixture Coverage:** `1,019` fixture cases across `35` fixture files, plus automated Python `unittest` suites:
  - Functional contracts (`6/6` passing): state-transition rules, readiness-blocker enforcement, and template contract checks.
  - Pipeline integration (`5/5` passing): end-to-end stage handoffs, revision propagation, and negative-case rejection.
  - Adversarial robustness (`5/5` passing): prompt-injection isolation, ID-based character disambiguation, and rejection of unsupported/incomplete states.
  - Packaging & reproducibility (`7/7` passing): deterministic manifest (`release/package-manifest.json`) and reproducible ZIP archive verification.

---

## 3. Google Flow Capability Baseline & Verification Status

- **Baseline Date:** `2026-12-01`
- **Offline Prompt-Engineering & Contract Coverage:** Prompt templates, continuity handoff schemas, and negative/adversarial rules are verified offline.
- **Live Google Flow UI & Tier Traits (`NEEDS_VERIFICATION` / `NOT RUN`):** Live Google Flow web UI behaviors (such as tier-specific quotas, clip duration limits, and voice-lock/UI controls) were **not** executed against a live browser/Google Flow session in this offline build environment.

---

## 4. Known Limitations & Explicit Disclosures

1. **No `LICENSE` File in `0.1.0-rc1`:** `scripts/package_tool.py --validate` reports `WARN: No LICENSE file present in repository`. A `LICENSE` file should be added prior to external Step 42 distribution.
2. **Live AI Host & LLM Evaluation `NOT RUN`:** Live AI-host skill import and live LLM prose/behavioral evaluations (`CFR-002`/`CFR-003`) were not executed in this offline environment.
3. **Offline Environment Constraints:** `3` external documentation URLs were not fetched offline, and optional third-party Python packages (`jsonschema`, `PyYAML`) are not installed (validation uses Python stdlib deterministic checks).
4. **Documentation-and-Schema Skill Architecture:** CineForge Director is an AI skill and production-planning framework; it does not execute external video rendering, audio synthesis, or cloud API calls on its own.

---

## 5. Upgrade & Next-Step Path

- Before **Step 42 (Final Release Gate & Completion Sign-Off)**:
  1. Add an explicit `LICENSE` file at the repository root.
  2. Decide whether to rebuild the final release archive (`0.1.0` / Step 42) so it includes `LICENSE` and Step 41 audit documentation.
  3. Preserve disclosures for any `NOT RUN` live LLM, AI-host, or Google Flow UI checks.

