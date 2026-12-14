import json
from pathlib import Path
import unittest

from assurance import (
    drift,
    ingest,
    job_states,
    recall_by_group,
    reconcile,
    subgroup_alert,
)


HERE = Path(__file__).parent
DATA = json.loads((HERE / "fixtures.json").read_text())
PREDICTIONS = json.loads((HERE / "predictions.json").read_text())


def prediction_rows(name):
    rows: list[dict[str, str | int]] = []
    for group in PREDICTIONS[name]:
        rows.extend(
            {
                "group": group["group"],
                "label": 1,
                "prediction": int(i < group["true_positives"]),
            }
            for i in range(group["positive_labels"])
        )
    return rows


def group_rows(group, hits, total):
    return [
        {"group": group, "label": 1, "prediction": int(i < hits)} for i in range(total)
    ]


class DataAssuranceTests(unittest.TestCase):
    def test_replay_backfill_late_and_exact_duplicate(self):
        accepted, quarantine = ingest(DATA["events"])
        self.assertEqual(quarantine, [])
        self.assertEqual(len(accepted), 3)
        self.assertEqual(accepted["e1"]["source_region"], "unknown")
        self.assertEqual(job_states(accepted), {"j1": "completed", "j2": "submitted"})
        replay, _ = ingest(DATA["events"] + DATA["events"])
        self.assertEqual(replay, accepted)
        backfill, _ = ingest(list(reversed(DATA["events"])))
        self.assertEqual(backfill, accepted)
        self.assertEqual(
            reconcile(accepted, backfill),
            {"missing": [], "extra": [], "changed": [], "state_mismatch": False},
        )

    def test_quarantine_malformed_and_conflict(self):
        events, quarantine = ingest(
            DATA["events"] + [DATA["malformed"], DATA["conflict"]]
        )
        self.assertNotIn("e2", events)
        self.assertEqual(
            {entry["reason"] for entry in quarantine}, {"invalid", "conflicting_id"}
        )
        conflict_records = [
            entry["record"]
            for entry in quarantine
            if entry["reason"] == "conflicting_id"
        ]
        self.assertCountEqual(conflict_records, [DATA["events"][2], DATA["conflict"]])
        self.assertEqual(
            next(
                entry["record"] for entry in quarantine if entry["reason"] == "invalid"
            ),
            DATA["malformed"],
        )
        all_records = DATA["events"] + [DATA["malformed"], DATA["conflict"]]
        reversed_events, reversed_quarantine = ingest(list(reversed(all_records)))
        self.assertEqual(events, reversed_events)
        self.assertEqual(quarantine, reversed_quarantine)
        corrected, remaining = ingest(DATA["events"])
        self.assertIn("e2", corrected)
        self.assertEqual(remaining, [])

    def test_fractional_timestamp_order(self):
        records = [
            {
                "version": 1,
                "event_id": "z",
                "job_id": "j",
                "event_type": "submitted",
                "timestamp": "2026-01-01T00:00:00Z",
            },
            {
                "version": 1,
                "event_id": "a",
                "job_id": "j",
                "event_type": "completed",
                "timestamp": "2026-01-01T00:00:00.1Z",
            },
        ]
        events, quarantine = ingest(records)
        self.assertEqual(quarantine, [])
        self.assertEqual(job_states(events), {"j": "completed"})

    def test_ingest_quarantines_invalid_timestamp_shapes_and_schema_versions(self):
        valid = DATA["events"][0]
        variants = (
            {"timestamp": "2026-01-01Z"},
            {"timestamp": "2026-01-01T00:00:00.1234567Z"},
            {"timestamp": "2026-02-30T00:00:00Z"},
            {"version": True},
            {"version": 1.0},
            {"version": 1, "source_region": "east"},
        )
        for override in variants:
            with self.subTest(override=override):
                invalid = {**valid, "event_id": "invalid", **override}
                events, quarantine = ingest([valid, invalid])
                self.assertEqual(set(events), {valid["event_id"]})
                self.assertEqual([entry["reason"] for entry in quarantine], ["invalid"])
                self.assertEqual(quarantine[0]["record"], invalid)
                self.assertEqual(
                    job_states(events), {valid["job_id"]: valid["event_type"]}
                )

    def test_equal_counts_do_not_hide_dropped_identity(self):
        source, _ = ingest(DATA["events"])
        target = dict(source)
        target.pop("e2")
        target["e4"] = {**source["e1"], "event_id": "e4"}
        self.assertEqual(len(source), len(target))
        self.assertEqual(reconcile(source, target)["missing"], ["e2"])
        self.assertEqual(reconcile(source, target)["extra"], ["e4"])
        self.assertTrue(reconcile(source, target)["state_mismatch"])

    def test_group_recall_and_intervals(self):
        stable = recall_by_group(prediction_rows("stable"))
        self.assertEqual(stable["east"]["hits"], 18)
        self.assertAlmostEqual(stable["east"]["interval"][0], 0.698966, places=5)
        self.assertEqual(subgroup_alert(stable), "no alert")
        stable["north"] = {"recall": 1.0, "status": "insufficient"}
        self.assertEqual(subgroup_alert(stable), "insufficient")
        stable["west"] = recall_by_group(group_rows("west", 10, 20))["west"]
        self.assertEqual(subgroup_alert(stable), "review")
        gap_rows = prediction_rows("hidden_gap")
        gap = recall_by_group(gap_rows)
        self.assertEqual(
            sum(row["prediction"] for row in gap_rows) / len(gap_rows), 0.96
        )
        self.assertEqual(subgroup_alert(gap), "review")
        self.assertEqual(
            subgroup_alert(recall_by_group(prediction_rows("small"))), "insufficient"
        )
        self.assertEqual(
            recall_by_group([{"group": "east", "label": 0, "prediction": 1}])["east"][
                "status"
            ],
            "insufficient",
        )

    def test_total_variation_and_empty(self):
        self.assertEqual(
            drift(DATA["stable_first"], DATA["stable_second"]), (0.0, "no alert")
        )
        self.assertEqual(drift(DATA["stable_first"], DATA["shifted"]), (0.5, "review"))
        self.assertEqual(drift([], DATA["shifted"]), (None, "insufficient"))

    def test_alerts_respect_exact_thresholds(self):
        for hits, expected in ((15, "no alert"), (14, "no alert"), (13, "review")):
            with self.subTest(hits=hits):
                results = recall_by_group(
                    group_rows("east", 16, 20) + group_rows("west", hits, 20)
                )
                self.assertEqual(subgroup_alert(results), expected)
        baseline = ["a"] * 6 + ["b"] * 4
        for count, expected in ((7, "no alert"), (8, "no alert"), (9, "review")):
            with self.subTest(count=count):
                window = ["a"] * count + ["b"] * (10 - count)
                self.assertEqual(drift(baseline, window), ((count - 6) / 10, expected))


if __name__ == "__main__":
    unittest.main()
