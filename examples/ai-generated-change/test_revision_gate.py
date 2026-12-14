import json
from pathlib import Path
import shutil
import tempfile
import unittest

from revision_gate import bindings, decide, evaluate, reviewer_approval


ROOT = Path(__file__).parent
SCIENTIFIC = ROOT.parent / "scientific-analysis" / "workflow.py"


class ScientificChangeTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.candidate = self.root / "workflow.py"
        self.contract = self.root / "contract.json"
        self.checker = self.root / "oracle.py"
        self.gate = self.root / "gate.py"
        for source, target in (
            (SCIENTIFIC, self.candidate),
            (ROOT / "scientific-contract.json", self.contract),
            (ROOT / "scientific_oracle.py", self.checker),
            (ROOT / "revision_gate.py", self.gate),
        ):
            shutil.copy(source, target)
        self.approved = bindings(self.candidate, self.contract, self.checker, self.gate)

    def evaluate(self):
        return evaluate(
            self.candidate, self.contract, self.checker, self.gate, self.approved
        )

    def decision(self, evidence, reviewer="independent-reviewer", approval=None):
        if approval is None:
            approval = reviewer_approval(evidence, "author", reviewer, "approve")
        return decide(
            self.candidate,
            self.contract,
            self.checker,
            self.gate,
            self.approved,
            evidence,
            "author",
            reviewer,
            approval,
        )

    def test_actual_scientific_candidate_proceeds(self):
        evidence = self.evaluate()
        self.assertEqual(evidence["outcomes"], [True, True, True])
        self.assertEqual(self.decision(evidence), "proceed")
        self.assertEqual(self.decision(evidence, reviewer="author"), "hold")

    def test_faulty_change_and_repair(self):
        self.candidate.write_text(
            'def check_data(snapshot, protocol):\n    return {"status": "pass", "train_mean": 3.0, "test_mean": 7.0}\n'
        )
        evidence = self.evaluate()
        self.assertEqual(evidence["outcomes"], [True, False, False])
        self.assertEqual(self.decision(evidence), "hold")
        shutil.copy(SCIENTIFIC, self.candidate)
        self.assertEqual(self.decision(self.evaluate()), "proceed")

    def test_missing_checker_is_inconclusive_and_retry_succeeds(self):
        self.checker.unlink()
        evidence = self.evaluate()
        self.assertEqual(evidence["status"], "inconclusive")
        self.assertEqual(self.decision(evidence), "hold")
        shutil.copy(ROOT / "scientific_oracle.py", self.checker)
        self.assertEqual(self.decision(self.evaluate()), "proceed")

    def test_stale_candidate_and_protected_drift(self):
        evidence = self.evaluate()
        self.candidate.write_text(self.candidate.read_text() + "\n# changed revision\n")
        self.assertEqual(self.decision(evidence), "hold")
        self.assertEqual(self.decision(self.evaluate()), "proceed")
        for path in (self.contract, self.checker, self.gate):
            with self.subTest(path=path.name):
                original = path.read_text()
                path.write_text(original + "\n")
                self.assertEqual(self.evaluate()["status"], "inconclusive")
                self.assertEqual(self.decision(evidence), "hold")
                path.write_text(original)

    def test_empty_suite_cannot_pass(self):
        contract = json.loads(self.contract.read_text())
        contract["cases"] = []
        self.contract.write_text(json.dumps(contract))
        self.approved = bindings(self.candidate, self.contract, self.checker, self.gate)
        self.assertEqual(self.evaluate()["status"], "inconclusive")

    def test_approval_is_required_and_bound_to_reviewer_and_author(self):
        evidence = self.evaluate()
        approval = reviewer_approval(evidence, "author", "reviewer-a", "approve")
        args = (
            self.candidate,
            self.contract,
            self.checker,
            self.gate,
            self.approved,
            evidence,
            "author",
            "reviewer-a",
        )
        self.assertEqual(decide(*args), "hold")
        self.assertEqual(
            self.decision(None, reviewer="reviewer-a", approval=approval), "hold"
        )
        self.assertEqual(decide(*args, approval), "proceed")
        self.assertEqual(decide(*args[:-1], "reviewer-b", approval), "hold")
        self.assertEqual(
            decide(*args[:-2], "different-author", "reviewer-a", approval), "hold"
        )
        self.assertEqual(decide(*args, {**approval, "decision": "reject"}), "hold")
        self.assertEqual(decide(*args[:-1], "author", approval), "hold")

    def test_approval_is_bound_to_all_passing_evidence(self):
        evidence = self.evaluate()
        approval = reviewer_approval(
            evidence, "author", "independent-reviewer", "approve"
        )
        for changed in (
            {**evidence, "outcomes": []},
            {**evidence, "outcomes": [True]},
            {**evidence, "outcomes": [True, False, True]},
            {**evidence, "outcomes": [True, 1, True]},
        ):
            with self.subTest(changed=changed):
                self.assertEqual(self.decision(changed, approval=approval), "hold")
                self.assertEqual(
                    self.decision(
                        changed,
                        approval=reviewer_approval(
                            changed, "author", "independent-reviewer", "approve"
                        ),
                    ),
                    "hold",
                )
        self.assertEqual(
            self.decision({**evidence, "extra": "changed receipt"}, approval=approval),
            "hold",
        )
        self.candidate.write_text(self.candidate.read_text() + "\n# changed revision\n")
        fresh_evidence = self.evaluate()
        self.assertEqual(fresh_evidence["status"], "pass")
        self.assertEqual(self.decision(fresh_evidence, approval=approval), "hold")
        self.assertEqual(self.decision(fresh_evidence), "proceed")


if __name__ == "__main__":
    unittest.main()
