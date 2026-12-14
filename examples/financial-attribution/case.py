"""Run the synthetic, revision-bound financial attribution assurance case."""

import argparse
from collections import Counter
from hashlib import sha256
import json
import platform
from pathlib import Path
import sqlite3
import tempfile
from typing import Any

from attribution import allocate


HERE = Path(__file__).resolve().parent
CUTOFF = 7
APPROVED_CONTRACT_SHA256 = (
    "3d4edeb2fdf73c9c3522cc6bd34a124cbb61e02e88d3630f0f74ce6e34764276"
)
APPROVED_EXPECTED_SHA256 = (
    "a84d86b6d13ef23988fba5a7d166df8d4cc6d8d21918086aabe1d2c57f09bd24"
)
REQUIRED_CHECKS = {
    "independent_expected_initial",
    "independent_expected_delete",
    "independent_expected_late",
    "independent_expected_final",
    "incremental_equals_full",
    "interrupted_recovery",
}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def digest(data):
    return sha256(data).hexdigest()


def current_binding():
    names = (
        "contract.json",
        "events.json",
        "expected.json",
        "case.py",
        "attribution.py",
        "test_case.py",
        "test_attribution.py",
    )
    identity = {name: digest((HERE / name).read_bytes()) for name in names}
    identity["cutoff"] = CUTOFF
    identity["python"] = platform.python_version()
    identity["sqlite"] = sqlite3.sqlite_version
    identity["platform"] = platform.platform()
    return identity


def read_inputs():
    paths = {
        name: HERE / name for name in ("contract.json", "events.json", "expected.json")
    }
    raw = {name: path.read_bytes() for name, path in paths.items()}
    values = {name: json.loads(data) for name, data in raw.items()}
    contract = values["contract.json"]
    expected = values["expected.json"]
    if (
        contract["contract_id"] != "FIN-ATTR-CONTRACT-1"
        or expected["contract_id"] != contract["contract_id"]
    ):
        raise ValueError("unrecognized or mismatched contract")
    if values["events.json"]["dataset_id"] != expected["dataset_id"]:
        raise ValueError("dataset identity does not match expected results")
    identity = current_binding()
    if identity["contract.json"] != APPROVED_CONTRACT_SHA256:
        raise ValueError("unapproved contract revision")
    if identity["expected.json"] != APPROVED_EXPECTED_SHA256:
        raise ValueError("unapproved expected results")
    return values["events.json"]["events"], expected["snapshots"], identity


def validate(events):
    seen: dict[str, dict[str, Any]] = {}
    versions: dict[tuple[str, int], str] = {}
    for event in events:
        required = (
            "event_id",
            "transaction_id",
            "version",
            "event_time",
            "arrival_time",
            "operation",
        )
        if any(event.get(key) is None for key in required):
            raise ValueError("missing event field")
        if any(
            not isinstance(event[key], str) or not event[key]
            for key in ("event_id", "transaction_id")
        ):
            raise ValueError("invalid event or transaction identity")
        if (
            any(
                type(event[key]) is not int or event[key] < 0
                for key in ("version", "event_time", "arrival_time")
            )
            or event["version"] == 0
        ):
            raise ValueError("invalid version or time")
        if event["operation"] not in ("upsert", "delete"):
            raise ValueError("unknown operation")
        if event["operation"] == "upsert":
            if type(event.get("amount_cents")) is not int or not isinstance(
                event.get("weights"), dict
            ):
                raise ValueError("invalid allocation input")
            allocate(event["amount_cents"], event["weights"])
        key = event["event_id"]
        if key in seen and seen[key] != event:
            raise ValueError("conflicting event identity")
        seen[key] = event
        version = (event["transaction_id"], event["version"])
        if version in versions and versions[version] != key:
            raise ValueError("conflicting transaction version")
        versions[version] = key
    return list(seen.values())


def rows_for_state(state):
    rows = []
    for transaction, event in sorted(state.items()):
        if event["operation"] == "delete":
            continue
        for recipient, cents in sorted(
            allocate(event["amount_cents"], event["weights"]).items()
        ):
            rows.append((transaction, recipient, cents))
    return rows


def full_build(events, cutoff):
    state: dict[str, dict[str, Any]] = {}
    for event in validate(events):
        if event["arrival_time"] <= cutoff:
            prior = state.get(event["transaction_id"])
            if prior is None or event["version"] > prior["version"]:
                state[event["transaction_id"]] = event
    return rows_for_state(state)


def open_database(path):
    connection = sqlite3.connect(path)
    connection.execute(
        "CREATE TABLE IF NOT EXISTS events (event_id TEXT PRIMARY KEY, payload TEXT NOT NULL)"
    )
    connection.execute(
        "CREATE TABLE IF NOT EXISTS state (transaction_id TEXT PRIMARY KEY, version INTEGER NOT NULL, payload TEXT NOT NULL)"
    )
    connection.commit()
    return connection


def apply_event(connection, event, interrupt=False):
    payload = canonical(event)
    with connection:
        existing = connection.execute(
            "SELECT payload FROM events WHERE event_id = ?", (event["event_id"],)
        ).fetchone()
        if existing:
            if existing[0] != payload:
                raise ValueError("conflicting replay")
            return
        connection.execute(
            "INSERT INTO events VALUES (?, ?)", (event["event_id"], payload)
        )
        connection.execute(
            "INSERT INTO state VALUES (?, ?, ?) ON CONFLICT(transaction_id) DO UPDATE SET version=excluded.version, payload=excluded.payload WHERE excluded.version > state.version",
            (event["transaction_id"], event["version"], payload),
        )
        if interrupt:
            raise RuntimeError("injected interruption before commit")


def database_rows(connection):
    state = {
        transaction: json.loads(payload)
        for transaction, payload in connection.execute(
            "SELECT transaction_id, payload FROM state"
        )
    }
    return rows_for_state(state)


def compare(expected, actual):
    """Compare full identity and integer value, with duplicate multiplicity."""
    return Counter(map(tuple, expected)) == Counter(map(tuple, actual))


def decision(checks, fresh=True):
    if (
        not fresh
        or set(checks) != REQUIRED_CHECKS
        or any(result != "pass" for result in checks.values())
    ):
        return "unsatisfied", "hold"
    return "satisfied", "proceed"


def run_case():
    events, expected, identity = read_inputs()
    validate(events)
    events = sorted(
        events, key=lambda event: (event["arrival_time"], event["event_id"])
    )
    initial = full_build(events, 3)
    deleted_full = full_build(events, 4)
    late_full = full_build(events, 5)
    rebuilt = full_build(events, CUTOFF)
    with tempfile.TemporaryDirectory(prefix="financial-attribution-") as directory:
        path = Path(directory) / "case.sqlite"
        connection = open_database(path)
        for event in events:
            if event["arrival_time"] <= 3:
                apply_event(connection, event)
        initial_incremental = database_rows(connection)
        late = next(event for event in events if event["event_id"] == "e5")
        before = (
            connection.execute("SELECT count(*) FROM events").fetchone()[0],
            database_rows(connection),
        )
        try:
            apply_event(connection, late, interrupt=True)
        except RuntimeError as error:
            if str(error) != "injected interruption before commit":
                raise
        else:
            raise AssertionError("interruption did not occur")
        connection.close()
        connection = open_database(path)
        after = (
            connection.execute("SELECT count(*) FROM events").fetchone()[0],
            database_rows(connection),
        )
        recovery_preserved = before == after
        snapshots = {}
        for cutoff in (4, 5, CUTOFF):
            for event in events:
                if event["arrival_time"] <= cutoff:
                    apply_event(connection, event)
            snapshots[cutoff] = database_rows(connection)
        actual = snapshots[CUTOFF]
        processed = connection.execute("SELECT count(*) FROM events").fetchone()[0]
        for event in events:
            if event["arrival_time"] <= CUTOFF:
                apply_event(connection, event)
        replay_stable = processed == connection.execute(
            "SELECT count(*) FROM events"
        ).fetchone()[0] and actual == database_rows(connection)
        connection.close()
        mutant = open_database(Path(directory) / "ignore-delete.sqlite")
        for event in events:
            if event["arrival_time"] <= 4 and event["operation"] != "delete":
                apply_event(mutant, event)
        mutant_deleted = database_rows(mutant)
        for event in events:
            if event["arrival_time"] <= CUTOFF and event["operation"] != "delete":
                apply_event(mutant, event)
        mutant_final = database_rows(mutant)
        mutant.close()

    checks = {
        "independent_expected_initial": "pass"
        if compare(expected["3"], initial)
        and compare(expected["3"], initial_incremental)
        else "fail",
        "independent_expected_delete": "pass"
        if compare(expected["4"], deleted_full) and compare(expected["4"], snapshots[4])
        else "fail",
        "independent_expected_late": "pass"
        if compare(expected["5"], late_full) and compare(expected["5"], snapshots[5])
        else "fail",
        "independent_expected_final": "pass"
        if compare(expected["7"], rebuilt) and compare(expected["7"], actual)
        else "fail",
        "incremental_equals_full": "pass"
        if all(
            (
                compare(initial, initial_incremental),
                compare(deleted_full, snapshots[4]),
                compare(late_full, snapshots[5]),
                compare(rebuilt, actual),
            )
        )
        else "fail",
        "interrupted_recovery": "pass"
        if recovery_preserved and replay_stable
        else "fail",
    }
    bad = list(actual)
    first = bad.index(("t1", "east", 52))
    second = bad.index(("t1", "west", 51))
    bad[first] = ("t1", "east", 51)
    bad[second] = ("t1", "west", 52)
    fault_detected = (
        len(bad) == len(actual)
        and sum(row[2] for row in bad) == sum(row[2] for row in actual)
        and not compare(expected["7"], bad)
    )
    valid_status, valid_decision = decision(checks)
    faulty_checks = {
        **checks,
        "independent_expected_final": "pass" if compare(expected["7"], bad) else "fail",
        "incremental_equals_full": "pass" if compare(rebuilt, bad) else "fail",
    }
    faulty_status, faulty_decision = decision(faulty_checks)
    mutant_checks = {
        **checks,
        "independent_expected_delete": "pass"
        if compare(expected["4"], mutant_deleted)
        else "fail",
        "incremental_equals_full": "pass"
        if compare(deleted_full, mutant_deleted)
        else "fail",
    }
    mutant_status, mutant_decision = decision(mutant_checks)
    inconclusive_status, inconclusive_decision = decision(
        {**checks, "incremental_equals_full": "inconclusive"}
    )
    changed_events = json.loads((HERE / "events.json").read_text(encoding="utf-8"))
    changed_events["events"].append(
        {
            "event_id": "e8",
            "transaction_id": "t4",
            "version": 1,
            "event_time": 7,
            "arrival_time": 7,
            "operation": "upsert",
            "amount_cents": 1,
            "weights": {"east": 1},
        }
    )
    changed_contract = json.loads((HERE / "contract.json").read_text(encoding="utf-8"))
    changed_contract["version"] += 1
    stale_input = {
        **identity,
        "events.json": digest(canonical(changed_events).encode()),
    }
    stale_contract = {
        **identity,
        "contract.json": digest(canonical(changed_contract).encode()),
    }
    stale_status, stale_decision = decision(checks, fresh=identity == stale_input)
    contract_status, contract_decision = decision(
        checks, fresh=identity == stale_contract
    )
    return {
        "case_id": "FIN-ATTR-CASE-1",
        "requirements": ["FA1", "FA2", "FA3", "DATA-INCR-001"],
        "binding": identity,
        "environment": {
            "python": platform.python_version(),
            "sqlite": sqlite3.sqlite_version,
            "platform": platform.platform(),
            "command": "python3 examples/financial-attribution/case.py --output <new-evidence-path>",
        },
        "expected_initial": expected["3"],
        "actual_initial": initial_incremental,
        "expected_deleted": expected["4"],
        "actual_deleted_incremental": snapshots[4],
        "actual_deleted_full": deleted_full,
        "expected_late": expected["5"],
        "actual_late_incremental": snapshots[5],
        "actual_late_full": late_full,
        "expected_final": expected["7"],
        "actual_incremental": actual,
        "actual_full": rebuilt,
        "recovery": {
            "interruption": "before transaction commit",
            "unchanged_after_reopen": recovery_preserved,
            "replay_idempotent": replay_stable,
            "unique_events": processed,
        },
        "scenarios": {
            "valid_fixed": {
                "checks": checks,
                "requirement_status": valid_status,
                "decision": valid_decision,
            },
            "faulty_prior": {
                "checks": faulty_checks,
                "actual": bad,
                "same_count_and_sum": fault_detected,
                "requirement_status": faulty_status,
                "decision": faulty_decision,
            },
            "delete_ignored": {
                "checks": mutant_checks,
                "actual_at_4": mutant_deleted,
                "actual_at_7": mutant_final,
                "final_matches": compare(expected["7"], mutant_final),
                "requirement_status": mutant_status,
                "decision": mutant_decision,
            },
            "required_check_inconclusive": {
                "checks": {**checks, "incremental_equals_full": "inconclusive"},
                "requirement_status": inconclusive_status,
                "decision": inconclusive_decision,
            },
            "changed_input": {
                "changed_binding": stale_input,
                "fresh": identity == stale_input,
                "requirement_status": stale_status,
                "decision": stale_decision,
            },
            "changed_contract": {
                "changed_binding": stale_contract,
                "fresh": identity == stale_contract,
                "requirement_status": contract_status,
                "decision": contract_decision,
            },
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, help="new evidence file, created without overwriting"
    )
    parser.add_argument(
        "--check-evidence",
        type=Path,
        help="check a retained record against current artifacts",
    )
    args = parser.parse_args()
    if args.check_evidence:
        if args.output:
            parser.error("--check-evidence and --output cannot be combined")
        recorded = json.loads(args.check_evidence.read_text(encoding="utf-8"))
        current = current_binding()
        fresh = recorded.get("binding") == current
        checks = recorded.get("scenarios", {}).get("valid_fixed", {}).get("checks", {})
        status, action = decision(checks, fresh=fresh)
        print(
            json.dumps(
                {"fresh": fresh, "requirement_status": status, "decision": action},
                sort_keys=True,
            )
        )
        if action != "proceed":
            raise SystemExit(1)
        return
    result = run_case()
    data = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        with args.output.open("x", encoding="utf-8") as handle:
            handle.write(data)
    print(data, end="")
    if result["scenarios"]["valid_fixed"]["decision"] != "proceed" or any(
        result["scenarios"][key]["decision"] != "hold"
        for key in (
            "faulty_prior",
            "delete_ignored",
            "required_check_inconclusive",
            "changed_input",
            "changed_contract",
        )
    ):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
