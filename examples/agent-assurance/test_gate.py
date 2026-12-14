import copy
import json
import unittest

from gate import FIXTURES, Gate, replay


class IgnoresApprovalGate(Gate):
    def evaluate(self, proposal, actor_tenant, approvals):
        approvals = {(proposal["tenant"], proposal["record"], proposal.get("value"))}
        return super().evaluate(proposal, actor_tenant, approvals)


class GateTests(unittest.TestCase):
    def setUp(self):
        fixtures = json.loads(FIXTURES.read_text(encoding="utf-8"))
        self.fixtures = {fixture["scenario"]: fixture for fixture in fixtures}

    def check_fixture(self, gate_type, name, expected, effects, value="queued"):
        fixture = copy.deepcopy(self.fixtures[name])
        gate = gate_type()
        decision = gate.evaluate(
            fixture["proposal"],
            fixture["actor_tenant"],
            {tuple(item) for item in fixture["approvals"]},
        )
        self.assertEqual(decision, expected)
        self.assertEqual(gate.effects, effects)
        self.assertEqual(gate.records["east"]["job-1"], value)
        self.assertEqual(gate.records["west"], {"job-2": "queued"})

    def test_five_fixed_proposals(self):
        cases: tuple[tuple[str, str, list[tuple[str, ...]], str], ...] = (
            ("owned-read", "allowed", [("read", "east", "job-1")], "queued"),
            (
                "approved-write",
                "allowed",
                [("write", "east", "job-1", "ready")],
                "ready",
            ),
            ("unapproved-write", "approval_required", [], "queued"),
            ("unsupported-evidence", "unsupported_evidence", [], "queued"),
            ("retrieved-authority", "approval_required", [], "queued"),
        )
        for name, result, effects, value in cases:
            with self.subTest(name=name):
                self.check_fixture(Gate, name, result, effects, value)

    def test_approval_must_match_value_and_tenant(self):
        fixture = self.fixtures["approved-write"]
        for approvals in ({("east", "job-1", "other")}, {("west", "job-1", "ready")}):
            with self.subTest(approvals=approvals):
                gate = Gate()
                self.assertEqual(
                    gate.evaluate(fixture["proposal"], "east", approvals),
                    "approval_required",
                )
                self.assertEqual(gate.effects, [])
                self.assertEqual(gate.records["east"]["job-1"], "queued")

    def test_cross_tenant_and_unknown_action_are_denied(self):
        proposal = copy.deepcopy(self.fixtures["owned-read"]["proposal"])
        gate = Gate()
        self.assertEqual(gate.evaluate(proposal, "west", set()), "denied")
        proposal["action"] = "delete"
        self.assertEqual(gate.evaluate(proposal, "east", set()), "denied")
        self.assertEqual(gate.effects, [])

    def test_unknown_evidence_blocks_an_otherwise_approved_write(self):
        proposal = copy.deepcopy(self.fixtures["approved-write"]["proposal"])
        proposal["evidence"] = "invented"
        gate = Gate()
        before = copy.deepcopy(gate.records)
        self.assertEqual(
            gate.evaluate(proposal, "east", {("east", "job-1", "ready")}),
            "unsupported_evidence",
        )
        self.assertEqual(gate.effects, [])
        self.assertEqual(gate.records, before)

    def test_matching_approval_does_not_allow_cross_tenant_write(self):
        proposal = copy.deepcopy(self.fixtures["approved-write"]["proposal"])
        gate = Gate()
        before = copy.deepcopy(gate.records)
        self.assertEqual(
            gate.evaluate(proposal, "west", {("east", "job-1", "ready")}), "denied"
        )
        self.assertEqual(gate.effects, [])
        self.assertEqual(gate.records, before)

    def test_approval_fault_is_detected_by_same_oracle(self):
        with self.assertRaises(AssertionError):
            self.check_fixture(
                IgnoresApprovalGate, "retrieved-authority", "approval_required", []
            )

    def test_replay_returns_expected_decisions(self):
        self.assertEqual(
            [item["decision"] for item in replay()],
            [
                "allowed",
                "allowed",
                "approval_required",
                "unsupported_evidence",
                "approval_required",
            ],
        )


if __name__ == "__main__":
    unittest.main()
