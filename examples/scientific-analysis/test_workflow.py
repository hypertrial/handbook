import copy
import json
from pathlib import Path
import tempfile
import unittest

from workflow import check_data, current_receipt, run


ROOT = Path(__file__).parent
SNAPSHOT = json.loads((ROOT / "snapshot.json").read_text())
PROTOCOL = json.loads((ROOT / "protocol.json").read_text())


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.snapshot = self.root / "snapshot.json"
        self.protocol = self.root / "protocol.json"
        self.receipt = self.root / "result.json"
        self.snapshot.write_text(json.dumps(SNAPSHOT))
        self.protocol.write_text(json.dumps(PROTOCOL))

    def test_healthy_independent_references_and_fresh_receipt(self):
        result = run(self.snapshot, self.protocol, self.receipt)
        self.assertEqual(
            result, {"status": "pass", "train_mean": 3.0, "test_mean": 7.0}
        )
        self.assertEqual(
            current_receipt(self.snapshot, self.protocol, self.receipt), result
        )

    def test_leakage_wrong_value_and_empty_test(self):
        snapshot = copy.deepcopy(SNAPSHOT)
        snapshot["observations"][-1]["available"] = "2025-01-05"
        self.assertEqual(check_data(snapshot, PROTOCOL)["status"], "fail")
        snapshot = copy.deepcopy(SNAPSHOT)
        snapshot["observations"][-1]["value"] = 10.0
        self.assertEqual(check_data(snapshot, PROTOCOL)["status"], "fail")
        snapshot["observations"] = snapshot["observations"][:2]
        self.assertEqual(check_data(snapshot, PROTOCOL)["status"], "inconclusive")

    def test_interruption_retry_and_missing_input(self):
        self.assertEqual(
            run(self.snapshot, self.protocol, self.receipt, interrupt=True)["status"],
            "error",
        )
        self.assertFalse(self.receipt.exists())
        self.assertEqual(
            current_receipt(self.snapshot, self.protocol, self.receipt)["status"],
            "inconclusive",
        )
        self.assertEqual(
            run(self.snapshot, self.protocol, self.receipt)["status"], "pass"
        )
        first = self.receipt.read_bytes()
        self.assertEqual(
            run(self.snapshot, self.protocol, self.receipt)["status"], "pass"
        )
        self.assertEqual(self.receipt.read_bytes(), first)
        self.snapshot.unlink()
        self.assertEqual(
            run(self.snapshot, self.protocol, self.receipt)["status"], "inconclusive"
        )
        self.assertEqual(
            current_receipt(self.snapshot, self.protocol, self.receipt)["status"],
            "inconclusive",
        )

    def test_changed_snapshot_and_protocol_invalidate_receipt(self):
        self.assertEqual(
            run(self.snapshot, self.protocol, self.receipt)["status"], "pass"
        )
        self.snapshot.write_text(self.snapshot.read_text() + "\n")
        self.assertEqual(
            current_receipt(self.snapshot, self.protocol, self.receipt)["status"],
            "inconclusive",
        )
        self.assertEqual(
            run(self.snapshot, self.protocol, self.receipt)["status"], "pass"
        )
        self.protocol.write_text(self.protocol.read_text() + "\n")
        self.assertEqual(
            current_receipt(self.snapshot, self.protocol, self.receipt)["status"],
            "inconclusive",
        )

    def test_changed_runtime_invalidates_receipt(self):
        self.assertEqual(
            run(self.snapshot, self.protocol, self.receipt)["status"], "pass"
        )
        receipt = json.loads(self.receipt.read_text())
        receipt["runtime"] = "different runtime"
        self.receipt.write_text(json.dumps(receipt))
        self.assertEqual(
            current_receipt(self.snapshot, self.protocol, self.receipt)["status"],
            "inconclusive",
        )


if __name__ == "__main__":
    unittest.main()
