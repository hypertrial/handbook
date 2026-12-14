"""A bounded point-in-time analysis with revision-bound evidence and retry."""

from datetime import date
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import sys
import tempfile


IMPLEMENTATION = Path(__file__)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def check_data(snapshot, protocol):
    """Check declared dates and compare split means with independent references."""
    train_end = date.fromisoformat(protocol["train_end"])
    test_start = date.fromisoformat(protocol["test_start"])
    cutoff = date.fromisoformat(protocol["cutoff"])
    if not train_end < test_start <= cutoff:
        return {"status": "fail", "reason": "invalid split or cutoff"}
    rows = snapshot["observations"]
    if not rows or len({row["id"] for row in rows}) != len(rows):
        return {"status": "fail", "reason": "empty or duplicate observations"}
    training = []
    held_out = []
    for row in rows:
        day = date.fromisoformat(row["day"])
        available = date.fromisoformat(row["available"])
        if available >= day or day > cutoff or not math.isfinite(row["value"]):
            return {"status": "fail", "reason": "leakage, cutoff, or nonfinite value"}
        if day <= train_end:
            training.append(row["value"])
        elif day >= test_start:
            held_out.append(row["value"])
        else:
            return {"status": "fail", "reason": "observation outside split"}
    if not training or not held_out:
        return {"status": "inconclusive", "reason": "empty train or test split"}
    train_mean = sum(training) / len(training)
    test_mean = sum(held_out) / len(held_out)
    tolerance = protocol["tolerance"]
    if not math.isfinite(tolerance) or tolerance < 0:
        return {"status": "fail", "reason": "invalid tolerance"}
    matches = math.isclose(
        train_mean, protocol["expected_train_mean"], rel_tol=0, abs_tol=tolerance
    )
    matches = matches and math.isclose(
        test_mean, protocol["expected_test_mean"], rel_tol=0, abs_tol=tolerance
    )
    return {
        "status": "pass" if matches else "fail",
        "train_mean": train_mean,
        "test_mean": test_mean,
    }


def run(snapshot_path, protocol_path, output_path, interrupt=False):
    """Retain an atomic result; interruption leaves any prior receipt unchanged."""
    try:
        snapshot_bytes = Path(snapshot_path).read_bytes()
        protocol_bytes = Path(protocol_path).read_bytes()
        outcome = check_data(json.loads(snapshot_bytes), json.loads(protocol_bytes))
        receipt = {
            "outcome": outcome,
            "snapshot": sha256(snapshot_bytes).hexdigest(),
            "protocol": sha256(protocol_bytes).hexdigest(),
            "workflow": digest(IMPLEMENTATION),
            "runtime": sys.version,
        }
        target = Path(output_path)
        with tempfile.NamedTemporaryFile(
            mode="w", dir=target.parent, delete=False
        ) as file:
            temporary = Path(file.name)
            json.dump(receipt, file, sort_keys=True)
        try:
            if interrupt:
                return {"status": "error", "reason": "simulated interruption"}
            os.replace(temporary, target)
        finally:
            temporary.unlink(missing_ok=True)
        return outcome
    except FileNotFoundError:
        return {"status": "inconclusive", "reason": "missing input or output directory"}
    except (KeyError, TypeError, ValueError, OSError) as exc:
        return {"status": "error", "reason": str(exc)}


def current_receipt(snapshot_path, protocol_path, output_path):
    try:
        receipt = json.loads(Path(output_path).read_text())
        if (
            receipt["snapshot"] != digest(snapshot_path)
            or receipt["protocol"] != digest(protocol_path)
            or receipt["workflow"] != digest(IMPLEMENTATION)
            or receipt["runtime"] != sys.version
        ):
            return {"status": "inconclusive", "reason": "stale evidence"}
        return receipt["outcome"]
    except (OSError, KeyError, TypeError, ValueError):
        return {"status": "inconclusive", "reason": "missing or invalid evidence"}
