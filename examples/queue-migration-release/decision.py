"""Evaluate a synthetic queue migration using the handbook's existing models."""

import json
from pathlib import Path
import runpy


CASE_DIR = Path(__file__).resolve().parent
EXAMPLES_DIR = CASE_DIR.parent
DATA = runpy.run_path(str(EXAMPLES_DIR / "data-assurance" / "assurance.py"))
RECOVERY = runpy.run_path(str(EXAMPLES_DIR / "reliability-recovery" / "recovery.py"))


def evaluate(source_records, target_records, action):
    """Assess current snapshots for a rollout or rollback request."""
    if action not in ("rollout", "rollback"):
        raise ValueError(f"unsupported action: {action}")

    source, source_quarantine = DATA["ingest"](source_records)
    target, target_quarantine = DATA["ingest"](target_records)
    differences = DATA["reconcile"](source, target)
    reconciliation = {
        "source_count": len(source),
        "target_count": len(target),
        "source_quarantine": source_quarantine,
        "target_quarantine": target_quarantine,
        **differences,
    }
    if source_quarantine or target_quarantine:
        reconciliation["status"] = "fail"
    elif not source and not target:
        reconciliation["status"] = "inconclusive"
    elif (
        differences["missing"]
        or differences["extra"]
        or differences["changed"]
        or differences["state_mismatch"]
    ):
        reconciliation["status"] = "fail"
    else:
        reconciliation["status"] = "pass"

    if not target or target_quarantine:
        rollback = {
            "status": "inconclusive",
            "reason": "target is empty or has quarantined records",
        }
    else:
        recovery_records = [
            {
                "id": event_id,
                "value": {
                    field: event[field]
                    for field in ("job_id", "event_type", "timestamp")
                },
                "region": event["source_region"],
            }
            for event_id, event in sorted(target.items())
        ]
        migrated = RECOVERY["migrate"](recovery_records)
        try:
            previous = RECOVERY["read_legacy"](migrated)
        except RECOVERY["RollbackDataLoss"] as error:
            rollback = {"status": "fail", "reason": str(error)}
        else:
            restored_records = [
                {
                    "version": 1,
                    "event_id": record["id"],
                    **{
                        field: record["value"][field]
                        for field in ("job_id", "event_type", "timestamp")
                    },
                }
                for record in previous
            ]
            restored, restored_quarantine = DATA["ingest"](restored_records)
            if restored_quarantine or restored != target:
                rollback = {
                    "status": "fail",
                    "reason": "prior-reader round trip changed canonical events",
                }
            else:
                rollback = {
                    "status": "pass",
                    "reason": "prior-reader round trip preserved canonical events",
                }

    checks_pass = reconciliation["status"] == rollback["status"] == "pass"
    if action == "rollout":
        decision = "proceed" if checks_pass else "hold"
    else:
        decision = "rollback_eligible" if checks_pass else "block_rollback"
    reasons = []
    if reconciliation["status"] != "pass":
        reasons.append(f"reconciliation {reconciliation['status']}")
    if rollback["status"] != "pass":
        reasons.append(f"rollback compatibility {rollback['status']}")
    return {
        "action": action,
        "decision": decision,
        "reasons": reasons,
        "reconciliation": reconciliation,
        "rollback": rollback,
    }


def main():
    fixtures = json.loads((CASE_DIR / "fixtures.json").read_text(encoding="utf-8"))
    results = []
    for fixture in fixtures:
        result = evaluate(fixture["source"], fixture["target"], fixture["action"])
        results.append({"scenario": fixture["scenario"], **result})
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
