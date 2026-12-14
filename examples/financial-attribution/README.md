# Financial attribution pipeline

This synthetic Baseline-profile adoption illustrates an assurance case for one bounded financial decision. A hypothetical finance owner approves the rules below for these fixtures and owns the illustrative decision. These are assumed teaching requirements, with no recorded approval of a real business metric. The [assurance report](report.md) records the argument, retained runs and remaining obligations.

## Scope and requirements

The source is a versioned list of events in [events.json](events.json). Each event has an `event_id`, a transaction identity, an integer version, event time, arrival time, and an upsert or delete operation. Exact duplicate event IDs are idempotent. Different payloads for one event ID and different event IDs for one transaction/version are rejected. At a cutoff, only events whose arrival time is at most that cutoff are visible. The highest visible version is authoritative for each transaction, including tombstones. Event time describes the transaction occurrence and does not filter late arrivals.

The output grain is `(transaction_id, recipient)`. An upsert allocates signed integer USD cents among nonnegative integer weights with a positive total. Allocate by largest remainder and break ties by recipient name in ascending order. No null keys or amounts are permitted. The comparison is exact over the complete multiset of transaction, recipient and integer cents, with no numerical tolerance. Source history and `(transaction_id, version)` uniqueness are assumed for the stated fixture.

- **FA1** · Each transaction's allocations sum exactly to its integer amount, including refunds.
- **FA2** · Reconciliation compares the complete multiset of transaction, recipient, and amount tuples.
- **FA3** · The oracle rejects incorrect allocation even if the overall total remains unchanged.
- **DATA-INCR-001** · Incremental results match a full rebuild for the same versioned inputs, cutoff and temporal policy, including inserts, updates, deletes, duplicates, late arrivals, corrections and interruption recovery.

The illustrative owner approved [contract version 1](contract.json) for the example. The manually authored [expected results](expected.json) are independent of the allocation code. At cutoff 3, transaction `t1` is 51 and 50 cents. Transaction `t2` is 34, 33 and 33 cents. At cutoff 4, `t2` is absent and `t1` remains 51 and 50 cents. At cutoff 5, the two refund shares appear. At cutoff 7, `t1` is 52 and 51 cents, `t2` has three 34-cent shares, and late refund `t3` is minus 3 and minus 2 cents. Together the latter sum to 200 cents. `t2` is absent at cutoff 4 after a delete. The correction at arrival 7 restores it.

## Run from a clean checkout

Python 3.12 or 3.13 and its standard library are sufficient. From the handbook root:

```sh
python3 -m unittest discover -s examples/financial-attribution -v
python3 examples/financial-attribution/case.py --output /tmp/financial-attribution-evidence.json
python3 examples/financial-attribution/case.py --check-evidence /tmp/financial-attribution-evidence.json
```

Choose a fresh output filename. The command refuses to overwrite it. Without `--output`, the case prints its JSON without persisting it. The temporary SQLite database is removed at exit. The evidence output remains at the chosen path. The check command requires the same Python and SQLite versions, cutoff, contract, input, expected values, implementation and test harness fingerprints as the retained record. It returns nonzero and `hold` if they differ or a required recorded check failed, is missing, or is inconclusive. It assumes the retained JSON is authentic and protected by its storage owner.

The case compares an incremental SQLite materialization and full rebuild against independently stated results at cutoffs 3, 4, 5 and 7. A separate incremental control ignores deletion. It retains `t2` at cutoff 4 and the same oracle holds it, even though the later correction makes its cutoff 7 result match. Its transaction interruption is an injected exception between a state update and commit. It closes and reopens SQLite, checks that no effect survived, then retries all events and verifies idempotency. A deliberately faulty output swaps two cents while preserving count and total. The same comparator detects the fault and holds it. The corrected output is rerun through all required checks and proceeds within this synthetic scope. This is an injected faulty fixture and fixed result, with no claim of an actual historical code revision.

The record also shows an intentionally inconclusive required check and changed-input and changed-contract bindings. Each remains unsatisfied and produces `hold`. The portable tests make actual changes in a temporary copied case and confirm stale evidence is rejected. Reassessment needs a newly executed record against the accepted changed inputs or contract, followed by the owner's decision.

The claim concerns these fixed inputs, one local SQLite connection and one injected interruption point. The fixture does not establish real supplier completeness, business-policy validation, concurrent writers, production durability, taxes or currency conversion. Reopen on changes to the input, contract, cutoff, expected values, transformation, tests, Python or SQLite version, or the assumed source history.
