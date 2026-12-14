from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from recovery import Worker, migrate, paired_interval, read_legacy


class ForgotAppliedWorker(Worker):
    @classmethod
    def restart(cls, path, effects):
        worker = super().restart(path, effects)
        worker._applied.clear()
        return worker


class LostAckWorker(Worker):
    def deliver(self, job, crash_after_effect=False):
        super().deliver(job, crash_after_effect=True)


class RecoveryTests(unittest.TestCase):
    def check_recovery(self, worker_type):
        with TemporaryDirectory() as directory:
            checkpoint = Path(directory) / "checkpoint.json"
            effects: dict[str, int] = {}
            worker = worker_type(effects)
            worker.deliver("job", crash_after_effect=True)
            self.assertNotIn("job", worker.acknowledged)
            worker.checkpoint(checkpoint)
            worker = worker_type.restart(checkpoint, effects)
            worker.deliver("job")
            worker.deliver("job")
            self.assertEqual(effects, {"job": 1}, "R1: replay repeated a side effect")
            self.assertEqual(
                worker.acknowledged, {"job"}, "R2: replay lost the acknowledgment"
            )
            self.assertEqual(worker.clock, 3)

    def test_crash_retry_and_duplicate_delivery(self):
        self.check_recovery(Worker)

    def test_missing_ack_control_detected(self):
        with self.assertRaisesRegex(AssertionError, "R2"):
            self.check_recovery(LostAckWorker)

    def test_duplicate_side_effect_control_detected(self):
        with self.assertRaisesRegex(AssertionError, "R1"):
            self.check_recovery(ForgotAppliedWorker)

    def test_migration_replay_and_rollback(self):
        old = [{"id": "a", "value": 1}]
        first = migrate(old)
        self.assertEqual(migrate(list(first.values())), first)
        self.assertEqual(read_legacy(first), old)
        upgraded = migrate([{"id": "a", "value": 1, "region": "eu"}])
        self.assertEqual(upgraded["a"]["region"], "eu")
        with self.assertRaisesRegex(ValueError, "rollback"):
            read_legacy(upgraded)

    def test_bootstrap_fixed_paired_samples(self):
        exact = sorted(sum(sample) / 4 for sample in product((0, 1, 2, 3), repeat=4))
        expected = exact[int(len(exact) * 0.025)], exact[int(len(exact) * 0.975)]
        lower, upper = paired_interval([10, 20, 30, 40], [10, 21, 32, 43])
        self.assertLess(lower, upper)
        # The estimator uses 2,000 draws. Allow one step of the exact mean grid.
        self.assertAlmostEqual(lower, expected[0], delta=0.25)
        self.assertAlmostEqual(upper, expected[1], delta=0.25)
        with self.assertRaises(ValueError):
            paired_interval([], [])
        with self.assertRaises(ValueError):
            paired_interval([1], [2], iterations=0)
