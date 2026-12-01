#!/usr/bin/env python3
"""Deterministic, zero-dependency static integrity validator for CineForge Director."""

from __future__ import annotations

import json
import pathlib
import re
import sys


def parse_simple_frontmatter(text: str) -> tuple[dict, list[str]]:
    """Parse top-level YAML frontmatter from SKILL.md without external packages."""
    errors: list[str] = []
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, ["Missing opening YAML frontmatter delimiter '---'"]
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return {}, ["Missing closing YAML frontmatter delimiter '---'"]

    data: dict = {}
    current_map: str | None = None
    for raw in lines[1:end_idx]:
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        if raw.startswith("  ") and current_map is not None and ":" in raw:
            k, v = raw.strip().split(":", 1)
            data[current_map][k.strip()] = v.strip().strip('"').strip("'")
        elif ":" in raw:
            k, v = raw.split(":", 1)
            key = k.strip()
            val = v.strip()
            if val == "":
                data[key] = {}
                current_map = key
            else:
                data[key] = val.strip('"').strip("'")
                current_map = None
        else:
            errors.append(f"Unrecognized frontmatter line: {raw}")
    return data, errors


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    failures: list[str] = []
    warnings: list[str] = []

    # Layer A: Required Repository Inventory
    required_paths = [
        "SKILL.md",
        "docs/ROADMAP.md",
        "docs/PROJECT_DESIGN_BRIEF.md",
        "docs/ARCHITECTURE_DECISIONS.md",
        "docs/REQUIREMENTS_TRACEABILITY_MATRIX.md",
        "docs/FILE_ROLE_MATRIX.md",
        "docs/QA_TEST_STRATEGY.md",
        "docs/TEST_COVERAGE_MATRIX.md",
        "docs/QA_EVIDENCE_AND_RESULT_STANDARD.md",
        "schemas/skill-frontmatter.schema.json",
        "schemas/film-project-workflow.schema.json",
    ]
    for rel in required_paths:
        if not (root / rel).exists():
            failures.append(f"[Layer A] Missing required resource: {rel}")

    # Layer B: SKILL.md Entry-Point & Frontmatter Metadata
    skill_path = root / "SKILL.md"
    if skill_path.is_file():
        skill_text = skill_path.read_text(encoding="utf-8")
        skill_lines = skill_text.splitlines()
        if len(skill_lines) >= 500:
            failures.append(f"[Layer B] SKILL.md exceeds 500 lines ({len(skill_lines)})")
        fm, fm_errs = parse_simple_frontmatter(skill_text)
        for e in fm_errs:
            failures.append(f"[Layer B] {e}")
        name = fm.get("name", "")
        if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
            failures.append(f"[Layer B] Invalid SKILL.md name: {name!r}")
        desc = fm.get("description", "")
        if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
            failures.append("[Layer B] Invalid or empty SKILL.md description")

    # Layer C: Schema Parsing
    schema_files = sorted((root / "schemas").glob("*.json"))
    for sf in schema_files:
        try:
            obj = json.loads(sf.read_text(encoding="utf-8"))
            if not isinstance(obj, dict) or "$schema" not in obj:
                warnings.append(f"[Layer C] Schema missing $schema key: {sf.name}")
        except Exception as exc:
            failures.append(f"[Layer C] Invalid schema JSON {sf.name}: {exc}")

    # Layer D: Markdown Link Integrity (local links only; external links NOT RUN offline)
    link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]+)?\)")
    md_groups = (
        [root / "SKILL.md"]
        + sorted((root / "references").glob("*.md"))
        + sorted((root / "templates").glob("*.md"))
        + sorted((root / "docs").glob("*.md"))
    )
    external_urls = 0
    for mf in md_groups:
        if not mf.is_file():
            continue
        text = mf.read_text(encoding="utf-8")
        for m in link_re.finditer(text):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                external_urls += 1
                continue
            if target.startswith("<") or " " in target and not (mf.parent / target).exists():
                # Skip illustrative angle-bracket placeholders if present
                if target.startswith("<"):
                    continue
            resolved = (mf.parent / target).resolve()
            if not resolved.exists():
                failures.append(f"[Layer D] Broken link in {mf.relative_to(root)}: {target}")

    # Layer E & F: Fixture Integrity & ID Uniqueness
    fixture_files = sorted((root / "tests" / "fixtures").glob("*.json"))
    total_cases = 0
    for ff in fixture_files:
        try:
            data = json.loads(ff.read_text(encoding="utf-8"))
        except Exception as exc:
            failures.append(f"[Layer F] Malformed JSON fixture {ff.name}: {exc}")
            continue
        cases = data.get("cases") or data.get("test_cases") or data.get("fixtures")
        if not isinstance(cases, list) or len(cases) == 0:
            warnings.append(f"[Layer F] Fixture has no non-empty cases list: {ff.name}")
            continue
        seen_ids: set[str] = set()
        for c in cases:
            cid = c.get("id") or c.get("case_id")
            if not cid or not isinstance(cid, str):
                failures.append(f"[Layer F] Case missing string id in {ff.name}")
                continue
            if cid in seen_ids:
                failures.append(f"[Layer E] Duplicate case ID {cid} in {ff.name}")
            seen_ids.add(cid)
            total_cases += 1

    # Layer G: Requirements Traceability Consistency (CFR-001..CFR-014)
    rtm_text = (root / "docs" / "REQUIREMENTS_TRACEABILITY_MATRIX.md").read_text(encoding="utf-8")
    tcm_text = (root / "docs" / "TEST_COVERAGE_MATRIX.md").read_text(encoding="utf-8")
    rtm_ids = set(re.findall(r"CFR-\d{3}", rtm_text))
    tcm_ids = set(re.findall(r"CFR-\d{3}", tcm_text))
    missing_in_tcm = sorted(rtm_ids - tcm_ids)
    if missing_in_tcm:
        failures.append(f"[Layer G] Requirements missing from TEST_COVERAGE_MATRIX.md: {missing_in_tcm}")

    print(f"SCHEMAS_VALIDATED: {len(schema_files)}")
    print(f"MARKDOWN_FILES_CHECKED: {len(md_groups)}")
    print(f"EXTERNAL_URLS_NOT_RUN_OFFLINE: {external_urls}")
    print(f"FIXTURE_FILES_CHECKED: {len(fixture_files)}")
    print(f"TOTAL_FIXTURE_CASES: {total_cases}")
    print(f"REQUIREMENTS_MAPPED: {len(tcm_ids)}/{len(rtm_ids)}")
    print(f"WARNINGS: {len(warnings)}")
    for w in warnings:
        print(f"  WARN: {w}")
    print(f"FAILURES: {len(failures)}")
    for f in failures:
        print(f"  FAIL: {f}")

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

