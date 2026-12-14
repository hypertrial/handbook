import json
from pathlib import Path
import unittest

from case import chain, events, reconcile, replay


FIXTURE = json.loads(Path(__file__).with_name("fixtures.json").read_text())


class BitcoinAnalyticsTests(unittest.TestCase):
    def test_reorganization_equals_clean_rebuild(self):
        result = replay(FIXTURE["blocks"], FIXTURE["initial_tip"], FIXTURE["final_tip"])
        rebuilt = events(chain(FIXTURE["blocks"], FIXTURE["final_tip"]))
        self.assertEqual(result, rebuilt)
        self.assertTrue(reconcile(result, FIXTURE["expected_final_events"], 12))
        self.assertNotIn("orphan", result)

    def test_orphaned_event_control_fails_same_oracle(self):
        result = replay(FIXTURE["blocks"], FIXTURE["initial_tip"], FIXTURE["final_tip"])
        result["orphan"] = 7
        self.assertFalse(reconcile(result, FIXTURE["expected_final_events"], 12))

    def test_missing_parent_and_nonwinning_chain_are_rejected(self):
        with self.assertRaises(ValueError):
            chain(FIXTURE["blocks"], "unknown")
        with self.assertRaises(ValueError):
            replay(FIXTURE["blocks"], "d", "b")


if __name__ == "__main__":
    unittest.main()
