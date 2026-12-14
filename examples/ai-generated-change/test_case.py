import json
from pathlib import Path
import shutil
import tempfile
import unittest

from case import decide, evaluate, fingerprint


ROOT = Path(__file__).parent


class ChangeTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.contract = self.root / "contract.json"
        self.candidate = self.root / "candidate.py"
        shutil.copy(ROOT / "contract.json", self.contract)
        shutil.copy(ROOT / "candidate.py", self.candidate)
        self.approved_contract_hash = fingerprint(self.contract)
        self.evidence = evaluate(
            self.candidate, self.contract, self.approved_contract_hash
        )

    def decision(self, author="implementer", reviewer="reviewer"):
        return decide(
            self.candidate,
            self.contract,
            self.approved_contract_hash,
            self.evidence,
            author,
            reviewer,
        )

    def test_candidate_is_accepted_with_independent_approval(self):
        self.assertEqual(self.evidence["outcomes"], [True, True, True])
        self.assertTrue(self.decision())

    def test_changed_candidate_and_self_approval_controls(self):
        self.candidate.write_text(self.candidate.read_text() + "\n# revised\n")
        self.assertFalse(self.decision())
        shutil.copy(ROOT / "candidate.py", self.candidate)
        self.assertFalse(self.decision(reviewer="implementer"))

    def test_altered_contract_control(self):
        contract = json.loads(self.contract.read_text())
        contract["checks"][-1]["expected"] = True
        self.contract.write_text(json.dumps(contract))
        self.assertFalse(self.decision())
        with self.assertRaises(ValueError):
            evaluate(self.candidate, self.contract, self.approved_contract_hash)

    def test_failing_candidate_is_not_accepted(self):
        self.candidate.write_text('print("true")\n')
        self.evidence = evaluate(
            self.candidate, self.contract, self.approved_contract_hash
        )
        self.assertEqual(self.evidence["outcomes"], [True, True, False])
        self.assertFalse(self.decision())


if __name__ == "__main__":
    unittest.main()
