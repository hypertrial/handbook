"""Evaluate a trusted scientific change with protected, fingerprinted checks."""

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def bindings(candidate, contract, checker, gate):
    return {
        "candidate": digest(candidate),
        "contract": digest(contract),
        "checker": digest(checker),
        "gate": digest(gate),
        "active_gate": digest(__file__),
        "runtime": sys.version,
    }


def evaluate(candidate, contract, checker, gate, approved):
    """Return pass, fail, or inconclusive with current immutable bindings."""
    try:
        before = bindings(candidate, contract, checker, gate)
        if before["gate"] != before["active_gate"] or any(
            before[key] != approved[key]
            for key in ("contract", "checker", "gate", "active_gate")
        ):
            return {"status": "inconclusive", "reason": "unapproved criteria or gate"}
        specification = json.loads(Path(contract).read_text())
        expected_count = len(specification["cases"])
        if not expected_count:
            return {"status": "inconclusive", "reason": "empty suite"}
        process = subprocess.run(
            [sys.executable, str(checker), str(candidate), str(contract)],
            capture_output=True,
            text=True,
            check=True,
            timeout=5,
        )
        outcomes = json.loads(process.stdout)
        if bindings(candidate, contract, checker, gate) != before:
            return {"status": "inconclusive", "reason": "changed during evaluation"}
        if not isinstance(outcomes, list) or len(outcomes) != expected_count:
            return {"status": "inconclusive", "reason": "missing check results"}
        if any(type(value) is not bool for value in outcomes):
            return {"status": "inconclusive", "reason": "invalid check results"}
        return {
            "status": "pass" if all(outcomes) else "fail",
            "bindings": before,
            "outcomes": outcomes,
        }
    except (
        OSError,
        KeyError,
        TypeError,
        ValueError,
        subprocess.SubprocessError,
    ) as exc:
        return {"status": "inconclusive", "reason": str(exc)}


def reviewer_approval(evidence, author, reviewer, decision):
    """Create a record for a separately supplied, protected reviewer decision."""
    receipt = json.dumps(
        evidence, sort_keys=True, separators=(",", ":"), allow_nan=False
    )
    return {
        "author": author,
        "reviewer": reviewer,
        "decision": decision,
        "evidence_sha256": sha256(receipt.encode("utf-8")).hexdigest(),
    }


def decide(
    candidate,
    contract,
    checker,
    gate,
    approved,
    evidence,
    author,
    reviewer,
    approval=None,
):
    try:
        current = bindings(candidate, contract, checker, gate)
        if current["gate"] != current["active_gate"] or any(
            current[key] != approved[key]
            for key in ("contract", "checker", "gate", "active_gate")
        ):
            return "hold"
        if (
            not isinstance(author, str)
            or not author.strip()
            or not isinstance(reviewer, str)
            or not reviewer.strip()
            or author == reviewer
        ):
            return "hold"
        if (
            not isinstance(evidence, dict)
            or evidence.get("status") != "pass"
            or evidence.get("bindings") != current
        ):
            return "hold"
        cases = json.loads(Path(contract).read_text())["cases"]
        outcomes = evidence.get("outcomes")
        if (
            not isinstance(cases, list)
            or not cases
            or not isinstance(outcomes, list)
            or len(outcomes) != len(cases)
            or any(outcome is not True for outcome in outcomes)
        ):
            return "hold"
        if approval != reviewer_approval(evidence, author, reviewer, "approve"):
            return "hold"
        return "proceed"
    except (OSError, KeyError, TypeError, ValueError):
        return "hold"
