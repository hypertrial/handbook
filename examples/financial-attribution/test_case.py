import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

from case import (
    apply_event,
    compare,
    database_rows,
    decision,
    full_build,
    open_database,
    read_inputs,
    run_case,
    validate,
)


HERE = Path(__file__).parent


class FinancialPipelineTests(unittest.TestCase):
    def test_complete_case_decisions_and_fix(self):
        result = run_case()
        scenarios = result["scenarios"]
        self.assertEqual(scenarios["valid_fixed"]["decision"], "proceed")
        self.assertEqual(scenarios["valid_fixed"]["requirement_status"], "satisfied")
        self.assertEqual(
            scenarios["faulty_prior"]["checks"]["incremental_equals_full"], "fail"
        )
        self.assertTrue(scenarios["faulty_prior"]["same_count_and_sum"])
        self.assertEqual(
            scenarios["delete_ignored"]["checks"]["independent_expected_delete"], "fail"
        )
        self.assertEqual(
            scenarios["delete_ignored"]["checks"]["incremental_equals_full"], "fail"
        )
        self.assertTrue(scenarios["delete_ignored"]["final_matches"])
        self.assertTrue(
            compare(result["expected_deleted"], result["actual_deleted_incremental"])
        )
        self.assertTrue(
            compare(result["expected_deleted"], result["actual_deleted_full"])
        )
        self.assertTrue(
            compare(result["expected_late"], result["actual_late_incremental"])
        )
        self.assertTrue(compare(result["expected_late"], result["actual_late_full"]))
        for name in (
            "faulty_prior",
            "delete_ignored",
            "required_check_inconclusive",
            "changed_input",
            "changed_contract",
        ):
            self.assertEqual(scenarios[name]["decision"], "hold")
            self.assertEqual(scenarios[name]["requirement_status"], "unsatisfied")
        self.assertTrue(result["recovery"]["unchanged_after_reopen"])
        self.assertTrue(result["recovery"]["replay_idempotent"])
        self.assertEqual(result["recovery"]["unique_events"], 7)
        self.assertEqual(decision({}), ("unsatisfied", "hold"))
        self.assertEqual(
            decision({"independent_expected_initial": "pass"}), ("unsatisfied", "hold")
        )
        self.assertEqual(decision({"required": "error"}), ("unsatisfied", "hold"))
        self.assertEqual(decision({"required": "not run"}), ("unsatisfied", "hold"))

    def test_snapshots_witness_delete_late_event_and_correction(self):
        events, expected, _ = read_inputs()
        self.assertTrue(compare(expected["3"], full_build(events, 3)))
        deleted = full_build(events, 4)
        self.assertTrue(compare(expected["4"], deleted))
        self.assertFalse(any(row[0] == "t2" for row in deleted))
        self.assertTrue(compare(expected["5"], full_build(events, 5)))
        self.assertIn(("t3", "east", -3), full_build(events, 5))
        self.assertTrue(compare(expected["7"], full_build(events, 7)))
        self.assertEqual(len(validate(events)), 7)

    def test_conflicting_event_and_version_are_rejected(self):
        events, _, _ = read_inputs()
        changed = dict(events[0], amount_cents=99)
        with self.assertRaisesRegex(ValueError, "conflicting event identity"):
            validate([events[0], changed])
        with self.assertRaisesRegex(ValueError, "conflicting transaction version"):
            validate([events[0], dict(events[0], event_id="different")])
        for override in (
            {"version": True},
            {"arrival_time": -1},
            {"transaction_id": ""},
        ):
            with self.subTest(override=override), self.assertRaises(ValueError):
                validate([dict(events[0], **override)])

    def test_interruption_and_conflicting_replay_leave_state_unchanged(self):
        events, _, _ = read_inputs()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "case.sqlite"
            connection = open_database(path)
            apply_event(connection, events[0])
            baseline = database_rows(connection)
            with self.assertRaises(RuntimeError):
                apply_event(connection, events[2], interrupt=True)
            connection.close()
            connection = sqlite3.connect(path)
            self.assertEqual(database_rows(connection), baseline)
            self.assertEqual(
                connection.execute("select count(*) from events").fetchone()[0], 1
            )
            with self.assertRaises(ValueError):
                apply_event(connection, dict(events[0], amount_cents=99))
            self.assertEqual(database_rows(connection), baseline)
            connection.close()

    def test_cli_persists_evidence_without_overwriting(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "evidence.json"
            command = [sys.executable, str(HERE / "case.py"), "--output", str(output)]
            completed = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(completed.returncode, 0, completed.stderr)
            saved = json.loads(output.read_text())
            self.assertEqual(saved, json.loads(completed.stdout))
            original = output.read_bytes()
            self.assertNotEqual(
                subprocess.run(command, capture_output=True).returncode, 0
            )
            self.assertEqual(output.read_bytes(), original)

    def test_retained_evidence_is_invalidated_by_changed_input_and_contract(self):
        import shutil

        with tempfile.TemporaryDirectory() as directory:
            case_dir = Path(directory) / "case"
            shutil.copytree(
                HERE, case_dir, ignore=shutil.ignore_patterns("__pycache__")
            )
            record = Path(directory) / "record.json"
            script = case_dir / "case.py"
            generated = subprocess.run(
                [sys.executable, str(script), "--output", str(record)],
                capture_output=True,
            )
            self.assertEqual(generated.returncode, 0, generated.stderr)
            check = [sys.executable, str(script), "--check-evidence", str(record)]
            self.assertEqual(subprocess.run(check, capture_output=True).returncode, 0)
            retained = json.loads(record.read_text())
            retained["binding"]["cutoff"] = 3
            record.write_text(json.dumps(retained))
            wrong_cutoff = subprocess.run(check, capture_output=True, text=True)
            self.assertNotEqual(wrong_cutoff.returncode, 0)
            self.assertEqual(json.loads(wrong_cutoff.stdout)["decision"], "hold")
            retained["binding"]["cutoff"] = 7
            retained["scenarios"]["valid_fixed"]["checks"][
                "incremental_equals_full"
            ] = "fail"
            record.write_text(json.dumps(retained))
            failed = subprocess.run(check, capture_output=True, text=True)
            self.assertNotEqual(failed.returncode, 0)
            self.assertEqual(json.loads(failed.stdout)["decision"], "hold")
            regenerated = subprocess.run(
                [
                    sys.executable,
                    str(script),
                    "--output",
                    str(record.with_name("fresh.json")),
                ],
                capture_output=True,
            )
            self.assertEqual(regenerated.returncode, 0, regenerated.stderr)
            record.write_bytes(record.with_name("fresh.json").read_bytes())
            events_path = case_dir / "events.json"
            original = events_path.read_text()
            changed = json.loads(original)
            changed["events"][0]["amount_cents"] += 1
            events_path.write_text(json.dumps(changed))
            stale = subprocess.run(check, capture_output=True, text=True)
            self.assertNotEqual(stale.returncode, 0)
            self.assertEqual(json.loads(stale.stdout)["decision"], "hold")
            events_path.write_text(original)
            contract_path = case_dir / "contract.json"
            original_contract = contract_path.read_text()
            contract = json.loads(original_contract)
            contract["version"] += 1
            contract_path.write_text(json.dumps(contract))
            stale = subprocess.run(check, capture_output=True, text=True)
            self.assertNotEqual(stale.returncode, 0)
            self.assertEqual(
                json.loads(stale.stdout)["requirement_status"], "unsatisfied"
            )
            unapproved = subprocess.run(
                [
                    sys.executable,
                    str(script),
                    "--output",
                    str(record.with_name("unapproved.json")),
                ],
                capture_output=True,
            )
            self.assertNotEqual(unapproved.returncode, 0)
            self.assertFalse(record.with_name("unapproved.json").exists())
            contract_path.write_text(original_contract)
            expected_path = case_dir / "expected.json"
            changed_expected = json.loads(expected_path.read_text())
            changed_expected["snapshots"]["7"][0][2] = 51
            expected_path.write_text(json.dumps(changed_expected))
            weak_oracle = subprocess.run(
                [
                    sys.executable,
                    str(script),
                    "--output",
                    str(record.with_name("weak-oracle.json")),
                ],
                capture_output=True,
            )
            self.assertNotEqual(weak_oracle.returncode, 0)
            self.assertFalse(record.with_name("weak-oracle.json").exists())
