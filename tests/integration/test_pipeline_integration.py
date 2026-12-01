#!/usr/bin/env python3
"""Read-only cross-stage integration tests for CineForge Director."""

import copy
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent


def validate_project_links(proj: dict) -> list[str]:
    """Verify cross-stage references, revisions, and continuity handoffs."""
    errors: list[str] = []
    char_ids = {c["id"] for c in proj["characters"]}
    loc_ids = {l["id"] for l in proj["locations"]}
    asset_ids = {a["id"] for a in proj["assets"]}
    scene_map = {s["id"]: s for s in proj["scenes"]}
    shot_map = {sh["id"]: sh for sh in proj["shots"]}
    prompt_map = {p["id"]: p for p in proj["prompts"]}
    clip_set = set(proj["sequence"]["clips"])
    run_map = {r["id"]: r for r in proj["runs"]}
    cand_map = {c["id"]: c for c in proj["candidates"]}
    rev_map = {rv["id"]: rv for rv in proj["reviews"]}

    for sc in proj["scenes"]:
        if sc["loc"] not in loc_ids:
            errors.append(f"Scene {sc['id']} references unknown location {sc['loc']}")
        for ch in sc["chars"]:
            if ch not in char_ids:
                errors.append(f"Scene {sc['id']} references unknown character {ch}")
        for ast in sc["assets"]:
            if ast not in asset_ids:
                errors.append(f"Scene {sc['id']} references unknown asset {ast}")

    for sh in proj["shots"]:
        sc = scene_map.get(sh["scene_id"])
        if not sc:
            errors.append(f"Shot {sh['id']} references unknown scene {sh['scene_id']}")
        elif sh["scene_rev"] != sc["script_rev"]:
            errors.append(f"Shot {sh['id']} has stale scene_rev {sh['scene_rev']} != {sc['script_rev']}")

    for prm in proj["prompts"]:
        if prm["shot_id"] not in shot_map:
            errors.append(f"Prompt {prm['id']} references unknown shot {prm['shot_id']}")

    for hnd in proj["sequence"]["handoffs"]:
        if hnd["from_clip"] not in clip_set or hnd["to_clip"] not in clip_set:
            errors.append(f"Handoff {hnd['id']} references unknown clip")

    for r in proj["runs"]:
        if r["prompt_id"] not in prompt_map:
            errors.append(f"Run {r['id']} references unknown prompt {r['prompt_id']}")

    for cnd in proj["candidates"]:
        if cnd["run_id"] not in run_map:
            errors.append(f"Candidate {cnd['id']} references unknown run {cnd['run_id']}")
        rv = rev_map.get(cnd.get("review_id"))
        if not rv or rv["candidate_id"] != cnd["id"]:
            errors.append(f"Candidate {cnd['id']} review linkage invalid")

    edt = proj["editorial"]
    for cid in edt["selected_candidates"]:
        cnd = cand_map.get(cid)
        if not cnd:
            errors.append(f"Editorial {edt['id']} selects unknown candidate {cid}")
        elif cnd.get("review_id") not in rev_map:
            errors.append(f"Editorial {edt['id']} selects unreviewed candidate {cid}")

    pkg = proj["post_prod_manifest"]
    if pkg["editorial_ref"] != edt["id"]:
        errors.append("Post-prod manifest editorial_ref mismatch")
    if proj["audio"]["editorial_ref"] != edt["id"]:
        errors.append("Audio plan editorial_ref mismatch")
    if proj["visual_look"]["editorial_ref"] != edt["id"]:
        errors.append("Visual look editorial_ref mismatch")

    return errors


def propagate_revision(proj: dict, target_scene_id: str, approved: bool) -> dict:
    """Return impacted/unaffected IDs for a scene revision without mutating input."""
    if not approved:
        return {"blocked": True, "affected": [], "unaffected": [sh["id"] for sh in proj["shots"]]}
    affected_shots = [sh["id"] for sh in proj["shots"] if sh["scene_id"] == target_scene_id]
    affected_prompts = [p["id"] for p in proj["prompts"] if p["shot_id"] in affected_shots]
    unaffected_shots = [sh["id"] for sh in proj["shots"] if sh["scene_id"] != target_scene_id]
    return {"blocked": False, "affected": affected_shots + affected_prompts, "unaffected": unaffected_shots}


class TestPipelineIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.pipeline_doc = json.loads(
            (ROOT / "tests" / "fixtures" / "integration-pipeline-cases.json").read_text(encoding="utf-8")
        )
        cls.rev_doc = json.loads(
            (ROOT / "tests" / "fixtures" / "integration-revision-propagation-cases.json").read_text(encoding="utf-8")
        )
        cls.base_project = cls.pipeline_doc["synthetic_project"]

    def test_integration_scenario_counts_and_uniqueness(self) -> None:
        all_cases = self.pipeline_doc["cases"] + self.rev_doc["cases"]
        self.assertGreaterEqual(len(all_cases), 30)
        ids = [c["id"] for c in all_cases]
        self.assertEqual(len(ids), len(set(ids)))

    def test_last_signal_end_to_end_chain_valid(self) -> None:
        errors = validate_project_links(self.base_project)
        self.assertEqual(errors, [])
        self.assertFalse(self.base_project["post_prod_manifest"]["master_exported"])
        self.assertTrue(self.base_project["runs"][0]["simulated"])

    def test_negative_missing_location_and_stale_scene_rev(self) -> None:
        broken = copy.deepcopy(self.base_project)
        broken["scenes"][0]["loc"] = "LOC-999"
        broken["shots"][0]["scene_rev"] = "v0.9"
        errors = validate_project_links(broken)
        self.assertIn("Scene SCN-001 references unknown location LOC-999", errors)
        self.assertIn("Shot SHT-001 has stale scene_rev v0.9 != v1.0", errors)

    def test_negative_broken_handoff_and_unreviewed_editorial_selection(self) -> None:
        broken = copy.deepcopy(self.base_project)
        broken["sequence"]["handoffs"][0]["from_clip"] = "CLP-999"
        broken["candidates"][0]["review_id"] = "REV-MISSING"
        errors = validate_project_links(broken)
        self.assertIn("Handoff HND-001 references unknown clip", errors)
        self.assertIn("Candidate CND-001 review linkage invalid", errors)

    def test_revision_propagation_and_change_isolation(self) -> None:
        blocked = propagate_revision(self.base_project, "SCN-001", approved=False)
        self.assertTrue(blocked["blocked"])
        self.assertEqual(blocked["affected"], [])

        approved = propagate_revision(self.base_project, "SCN-001", approved=True)
        self.assertFalse(approved["blocked"])
        self.assertEqual(set(approved["affected"]), {"SHT-001", "SHT-002", "PRM-001", "PRM-002"})
        self.assertEqual(approved["unaffected"], ["SHT-003"])


if __name__ == "__main__":
    unittest.main()

