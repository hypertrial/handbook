import copy
import json
from pathlib import Path
import unittest

from case import assess


FIXTURE = json.loads(Path(__file__).with_name("fixtures.json").read_text())


def evaluate(rows):
    return assess(rows, FIXTURE["train_end"], FIXTURE["test_start"])


class BacktestingTests(unittest.TestCase):
    def test_held_out_result(self):
        self.assertEqual(evaluate(FIXTURE["rows"]), (1, 2))

    def test_future_feature_control(self):
        rows = copy.deepcopy(FIXTURE["rows"])
        rows[-1]["feature_available"] = "2025-01-05"
        self.assertIsNone(evaluate(rows))

    def test_overlapping_or_empty_splits_rejected(self):
        self.assertIsNone(assess(FIXTURE["rows"], "2025-01-03", "2025-01-03"))
        self.assertIsNone(evaluate(FIXTURE["rows"][:2]))


if __name__ == "__main__":
    unittest.main()
