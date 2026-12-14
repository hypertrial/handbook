import copy
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from typing import Any, ClassVar
import unittest
from unittest.mock import patch

import decision


class MigrationDecisionTests(unittest.TestCase):
    fixtures: ClassVar[list[dict[str, Any]]]
    by_name: ClassVar[dict[str, dict[str, Any]]]

    @classmethod
    def setUpClass(cls):
        cls.fixtures = json.loads(
            (decision.CASE_DIR / "fixtures.json").read_text(encoding="utf-8")
        )
        cls.by_name = {fixture["scenario"]: fixture for fixture in cls.fixtures}

    def evaluate(self, name):
        fixture = self.by_name[name]
        return decision.evaluate(
            fixture["source"], fixture["target"], fixture["action"]
        )

    def test_reconciled_candidate_proceeds(self):
        result = self.evaluate("reconciled-candidate")
        self.assertEqual(result["decision"], "proceed")
        self.assertEqual(result["reasons"], [])
        self.assertEqual(result["reconciliation"]["status"], "pass")
        self.assertEqual(result["reconciliation"]["source_count"], 2)
        self.assertEqual(result["reconciliation"]["target_count"], 2)
        self.assertEqual(result["rollback"]["status"], "pass")

    def test_equal_counts_hide_replaced_identity(self):
        result = self.evaluate("equal-count-replacement")
        self.assertEqual(result["decision"], "hold")
        self.assertEqual(result["reconciliation"]["source_count"], 2)
        self.assertEqual(result["reconciliation"]["target_count"], 2)
        self.assertEqual(result["reconciliation"]["missing"], ["e1"])
        self.assertEqual(result["reconciliation"]["extra"], ["e3"])
        self.assertFalse(result["reconciliation"]["state_mismatch"])
        self.assertEqual(result["rollback"]["status"], "pass")
        self.assertIn("reconciliation fail", result["reasons"])

    def test_new_region_blocks_rollback_on_current_snapshot(self):
        result = self.evaluate("new-data-after-rollout")
        self.assertEqual(result["decision"], "block_rollback")
        self.assertEqual(result["reconciliation"]["status"], "pass")
        self.assertEqual(result["rollback"]["status"], "fail")
        self.assertIn("discard non-default region", result["rollback"]["reason"])

    def test_healthy_snapshot_is_eligible_for_rollback(self):
        fixture = self.by_name["reconciled-candidate"]
        result = decision.evaluate(fixture["source"], fixture["target"], "rollback")
        self.assertEqual(result["decision"], "rollback_eligible")

    def test_changed_content_is_detected(self):
        fixture = copy.deepcopy(self.by_name["reconciled-candidate"])
        fixture["target"][0]["timestamp"] = "2026-01-01T00:00:00Z"
        result = decision.evaluate(fixture["source"], fixture["target"], "rollout")
        self.assertEqual(result["decision"], "hold")
        self.assertEqual(result["reconciliation"]["changed"], ["e1"])
        self.assertFalse(result["reconciliation"]["state_mismatch"])
        self.assertEqual(result["rollback"]["status"], "pass")

    def test_quarantine_on_either_side_holds(self):
        for side in ("source", "target"):
            with self.subTest(side=side):
                fixture = copy.deepcopy(self.by_name["reconciled-candidate"])
                fixture[side].append({"version": 1, "event_id": "invalid"})
                result = decision.evaluate(
                    fixture["source"], fixture["target"], "rollout"
                )
                self.assertEqual(result["decision"], "hold")
                self.assertEqual(result["reconciliation"]["status"], "fail")
                self.assertEqual(
                    result["reconciliation"][side + "_quarantine"][0]["reason"],
                    "invalid",
                )
                expected = "inconclusive" if side == "target" else "pass"
                self.assertEqual(result["rollback"]["status"], expected)

    def test_empty_snapshots_do_not_proceed_or_allow_rollback(self):
        for action, expected in (("rollout", "hold"), ("rollback", "block_rollback")):
            with self.subTest(action=action):
                result = decision.evaluate([], [], action)
                self.assertEqual(result["decision"], expected)
                self.assertEqual(result["reconciliation"]["status"], "inconclusive")
                self.assertEqual(result["rollback"]["status"], "inconclusive")

    def test_one_empty_snapshot_reports_identity_mismatch(self):
        fixture = self.by_name["reconciled-candidate"]
        for source, target, field in (
            ([], fixture["target"], "extra"),
            (fixture["source"], [], "missing"),
        ):
            with self.subTest(field=field):
                result = decision.evaluate(source, target, "rollout")
                self.assertEqual(result["decision"], "hold")
                self.assertEqual(result["reconciliation"]["status"], "fail")
                self.assertEqual(result["reconciliation"][field], ["e1", "e2"])

    def test_prior_reader_extra_keys_do_not_override_identity(self):
        fixture = self.by_name["reconciled-candidate"]
        real_reader = decision.RECOVERY["read_legacy"]

        def extra_fields_reader(records):
            previous = real_reader(records)
            previous[0]["value"]["event_id"] = "different"
            previous[0]["value"]["version"] = 99
            return previous

        with patch.dict(decision.RECOVERY, {"read_legacy": extra_fields_reader}):
            result = decision.evaluate(fixture["source"], fixture["target"], "rollback")
        self.assertEqual(result["decision"], "rollback_eligible")

    def test_silent_round_trip_loss_is_detected(self):
        fixture = self.by_name["reconciled-candidate"]
        real_reader = decision.RECOVERY["read_legacy"]

        def changed_reader(records):
            previous = real_reader(records)
            previous[0]["value"]["timestamp"] = "2026-01-01T00:00:00Z"
            return previous

        with patch.dict(decision.RECOVERY, {"read_legacy": changed_reader}):
            result = decision.evaluate(fixture["source"], fixture["target"], "rollback")
        self.assertEqual(result["reconciliation"]["status"], "pass")
        self.assertEqual(result["rollback"]["status"], "fail")
        self.assertIn("changed canonical events", result["rollback"]["reason"])
        self.assertEqual(result["decision"], "block_rollback")

    def test_unknown_action_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unsupported action"):
            decision.evaluate([], [], "unknown")

    def test_cli_reports_all_scenarios_deterministically(self):
        command = [sys.executable, str(decision.CASE_DIR / "decision.py")]
        first = subprocess.run(command, capture_output=True, text=True, check=True)
        second = subprocess.run(command, capture_output=True, text=True, check=True)
        self.assertEqual(first.stdout, second.stdout)
        self.assertEqual(first.stderr, "")
        results = json.loads(first.stdout)
        self.assertEqual(
            [(r["scenario"], r["decision"]) for r in results],
            [
                ("reconciled-candidate", "proceed"),
                ("equal-count-replacement", "hold"),
                ("new-data-after-rollout", "block_rollback"),
            ],
        )

    def test_missing_fixture_exits_without_approval(self):
        with TemporaryDirectory() as temporary:
            destination = Path(temporary) / "examples"
            destination.mkdir()
            for name in (
                "queue-migration-release",
                "data-assurance",
                "reliability-recovery",
            ):
                shutil.copytree(
                    decision.EXAMPLES_DIR / name,
                    destination / name,
                    ignore=shutil.ignore_patterns("__pycache__"),
                )
            (destination / "queue-migration-release" / "fixtures.json").unlink()
            run = subprocess.run(
                [
                    sys.executable,
                    str(destination / "queue-migration-release" / "decision.py"),
                ],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(run.returncode, 0)
            self.assertEqual(run.stdout, "")
            self.assertIn("fixtures.json", run.stderr)

    def test_unexpected_error_does_not_print_partial_results(self):
        real_evaluate = decision.evaluate
        calls = 0

        def fail_second(*args):
            nonlocal calls
            calls += 1
            if calls == 2:
                raise RuntimeError("unexpected failure")
            return real_evaluate(*args)

        output = io.StringIO()
        with (
            patch.object(decision, "evaluate", side_effect=fail_second),
            redirect_stdout(output),
        ):
            with self.assertRaisesRegex(RuntimeError, "unexpected failure"):
                decision.main()
        self.assertEqual(output.getvalue(), "")

    def test_unexpected_reader_value_error_aborts_without_partial_results(self):
        real_reader = decision.RECOVERY["read_legacy"]
        calls = 0

        def fail_second(records):
            nonlocal calls
            calls += 1
            if calls == 2:
                raise ValueError("reader failed to decode record metadata")
            return real_reader(records)

        output = io.StringIO()
        with (
            patch.dict(decision.RECOVERY, {"read_legacy": fail_second}),
            redirect_stdout(output),
        ):
            with self.assertRaisesRegex(
                ValueError, "reader failed to decode record metadata"
            ):
                decision.main()
        self.assertEqual(calls, 2)
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
