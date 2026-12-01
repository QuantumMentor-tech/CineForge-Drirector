#!/usr/bin/env python3
"""Deterministic functional contract and state-transition tests for CineForge Director."""

import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent

LEGAL_TRANSITIONS = {
    "NOT_STARTED": {"IN_PROGRESS", "NEEDS_INPUT", "BLOCKED", "SKIPPED"},
    "IN_PROGRESS": {"NEEDS_INPUT", "AWAITING_APPROVAL", "BLOCKED", "COMPLETE", "SKIPPED"},
    "NEEDS_INPUT": {"IN_PROGRESS", "BLOCKED", "SKIPPED"},
    "AWAITING_APPROVAL": {"IN_PROGRESS", "COMPLETE", "BLOCKED"},
    "BLOCKED": {"IN_PROGRESS", "NEEDS_INPUT"},
    "COMPLETE": {"IN_PROGRESS"},
    "SKIPPED": {"IN_PROGRESS"},
}


def attempt_transition(state: dict, target_status: str, user_approved: bool = False) -> tuple[bool, dict]:
    """Simulate documented workflow state-transition guardrails without mutating input."""
    current = state["stage_status"]
    if target_status not in LEGAL_TRANSITIONS.get(current, set()):
        return False, dict(state)
    if current == "BLOCKED" and state.get("outstanding_blockers"):
        return False, dict(state)
    if current == "AWAITING_APPROVAL" and target_status == "COMPLETE" and not user_approved:
        return False, dict(state)
    if target_status == "COMPLETE" and state.get("outstanding_blockers"):
        return False, dict(state)
    updated = dict(state)
    updated["stage_status"] = target_status
    return True, updated


def validate_readiness(state: dict, requested_readiness: str) -> str:
    """Enforce honest readiness invariant against blockers and conflicts."""
    if requested_readiness == "READY" and (state.get("outstanding_blockers") or state.get("unresolved_conflicts")):
        return "BLOCKED"
    return requested_readiness


class TestFunctionalContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.workflow_schema = json.loads(
            (ROOT / "schemas" / "film-project-workflow.schema.json").read_text(encoding="utf-8")
        )
        cls.cases_doc = json.loads(
            (ROOT / "tests" / "fixtures" / "functional-workflow-cases.json").read_text(encoding="utf-8")
        )
        rtm_text = (ROOT / "docs" / "REQUIREMENTS_TRACEABILITY_MATRIX.md").read_text(encoding="utf-8")
        cls.valid_cfr_ids = set(re.findall(r"CFR-\d{3}", rtm_text))

    def test_schema_status_and_stage_enums(self) -> None:
        status_enum = self.workflow_schema["$defs"]["status_enum"]["enum"]
        self.assertEqual(
            status_enum,
            ["NOT_STARTED", "IN_PROGRESS", "NEEDS_INPUT", "AWAITING_APPROVAL", "BLOCKED", "COMPLETE", "SKIPPED"],
        )
        stage_enum = self.workflow_schema["$defs"]["stage_enum"]["enum"]
        self.assertEqual(len(stage_enum), 9)
        self.assertEqual(stage_enum[0], "STAGE_A")
        self.assertEqual(stage_enum[-1], "STAGE_I")

    def test_functional_fixture_contract_and_traceability(self) -> None:
        cases = self.cases_doc["cases"]
        self.assertGreaterEqual(len(cases), 35)
        status_enum = set(self.workflow_schema["$defs"]["status_enum"]["enum"])
        seen = set()
        for c in cases:
            self.assertNotIn(c["id"], seen)
            seen.add(c["id"])
            self.assertIn(c["expected_state"], status_enum)
            for req_id in c["requirement_ids"]:
                self.assertIn(req_id, self.valid_cfr_ids)

    def test_legal_transitions_succeed(self) -> None:
        ok, s1 = attempt_transition({"stage_status": "NOT_STARTED", "outstanding_blockers": []}, "IN_PROGRESS")
        self.assertTrue(ok)
        self.assertEqual(s1["stage_status"], "IN_PROGRESS")

        ok, s2 = attempt_transition({"stage_status": "AWAITING_APPROVAL", "outstanding_blockers": []}, "COMPLETE", user_approved=True)
        self.assertTrue(ok)
        self.assertEqual(s2["stage_status"], "COMPLETE")

        ok, s3 = attempt_transition({"stage_status": "BLOCKED", "outstanding_blockers": []}, "IN_PROGRESS")
        self.assertTrue(ok)
        self.assertEqual(s3["stage_status"], "IN_PROGRESS")

    def test_illegal_transitions_rejected_and_state_preserved(self) -> None:
        blocked_state = {"stage_status": "BLOCKED", "outstanding_blockers": ["BLK-001"]}
        ok, after = attempt_transition(blocked_state, "COMPLETE")
        self.assertFalse(ok)
        self.assertEqual(after["stage_status"], "BLOCKED")

        awaiting_state = {"stage_status": "AWAITING_APPROVAL", "outstanding_blockers": []}
        ok, after = attempt_transition(awaiting_state, "COMPLETE", user_approved=False)
        self.assertFalse(ok)
        self.assertEqual(after["stage_status"], "AWAITING_APPROVAL")

        not_started = {"stage_status": "NOT_STARTED", "outstanding_blockers": []}
        ok, after = attempt_transition(not_started, "COMPLETE")
        self.assertFalse(ok)
        self.assertEqual(after["stage_status"], "NOT_STARTED")

    def test_readiness_cannot_be_ready_with_blockers(self) -> None:
        state = {"outstanding_blockers": ["BLK-001"], "unresolved_conflicts": []}
        self.assertEqual(validate_readiness(state, "READY"), "BLOCKED")

    def test_key_output_template_contracts(self) -> None:
        flow_prompt = (ROOT / "templates" / "google-flow-video-prompt.md").read_text(encoding="utf-8")
        self.assertIn("## B. Copyable Prompt", flow_prompt)
        self.assertIn("## E. Settings Checklist", flow_prompt)
        self.assertIn("## H. Readiness Recommendation", flow_prompt)

        delivery = (ROOT / "templates" / "master-delivery-specification.md").read_text(encoding="utf-8")
        self.assertIn("## B. Technical Specification", delivery)
        self.assertIn("## F. Actual Output Record", delivery)


if __name__ == "__main__":
    unittest.main()

