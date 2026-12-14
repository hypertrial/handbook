import copy
import json
from pathlib import Path
import unittest

from case import assess


FIXTURE = json.loads(Path(__file__).with_name("fixtures.json").read_text())


def accepted(partitions):
    return assess(
        partitions,
        FIXTURE["required_partitions"],
        FIXTURE["cutoff"],
        FIXTURE["expected"],
    )


class PredictionDataTests(unittest.TestCase):
    def test_complete_point_in_time_fixture(self):
        self.assertTrue(accepted(FIXTURE["partitions"]))

    def test_missing_partition_control(self):
        partitions = copy.deepcopy(FIXTURE["partitions"])
        del partitions["2025-01-02"]
        self.assertFalse(accepted(partitions))

    def test_future_resolution_control(self):
        partitions = copy.deepcopy(FIXTURE["partitions"])
        partitions["2025-01-02"][0]["available_at"] = "2025-01-03T12:00:01Z"
        self.assertFalse(accepted(partitions))

    def test_duplicate_identity_and_empty_expected_are_rejected(self):
        partitions = copy.deepcopy(FIXTURE["partitions"])
        partitions["2025-01-02"].append(partitions["2025-01-01"][0])
        self.assertFalse(accepted(partitions))
        self.assertFalse(
            assess(
                FIXTURE["partitions"],
                FIXTURE["required_partitions"],
                FIXTURE["cutoff"],
                {},
            )
        )


if __name__ == "__main__":
    unittest.main()
