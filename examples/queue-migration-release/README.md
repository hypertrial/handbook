# Queue migration release case

A queue event store moves from schema version 1 to version 2, which can retain a source region. The release owner needs evidence that the upgraded snapshot preserves event identities and content, and that a rollback would preserve the data in the current snapshot. This offline case uses small synthetic snapshots and models the previous reader only to assess that second question.

## Requirements

These are assumed requirements for the example. The source snapshot is the expected event set and the target snapshot represents the stored event set. Each is supplied separately.

| ID | Property | Evidence |
|---|---|---|
| QM-1 | The source and target contain the same nonempty set of canonical events and materialize the same job states, with no quarantined records on either side. | Use the [data assurance case](../data-assurance/README.md) to ingest each snapshot and compare accepted counts, missing, extra and changed event IDs, and the materialized state. |
| QM-2 | Reading a nonempty, quarantine-free target through the prior-version recovery model and interpreting the result as canonical events preserves the exact target event map. | Use the [recovery case](../reliability-recovery/README.md) to model the read. The adapter carries event ID, job ID, event type and timestamp, and maps `source_region` to the model's `region`. Re-ingest the result and compare it with the original target. A modeled data-loss rejection or changed result fails the check. An empty or quarantined target gives inconclusive evidence. |
| QM-3 | A rollout proceeds, or a rollback becomes eligible, only when both checks pass on the snapshots supplied for that request. | Run the same evaluator for each request and compare its decision and diagnostics with the expected result. |

## Run the case

From the handbook root with Python 3.12 or 3.13:

```sh
python3 examples/queue-migration-release/decision.py
python3 -m unittest discover -s examples/queue-migration-release -v
```

If `python3 --version` prints another version, substitute `python3.12` or `python3.13`, or use the full path to that interpreter.

The first command prints one JSON array for the three fixtures. Inspect each result's requested action, decision, reconciliation findings, and rollback result. Holds and blocks are expected demonstration outcomes. Missing fixtures and unexpected evaluator errors cause a nonzero exit before any decisions are printed. See the [assurance report](report.md) for observed results, artifact fingerprints, and the test environment.

| Scenario | Evidence in the fixture | Expected decision |
|---|---|---|
| Reconciled candidate | The two snapshots contain `e1` and `e2`, both with the default region after normalization. The modeled read preserves both events. | `proceed` with the illustrated rollout. |
| Equal-count replacement | The target replaces `e1` with `e3`. Both snapshots still contain two accepted events and produce the same job state. The modeled rollback preserves the target snapshot. | `hold` rollout because `e1` is missing and `e3` is extra. |
| New data after rollout | Both current snapshots contain a new `e4` with region `east`. Reconciliation passes. The prior reader rejects the stored region. | `block_rollback` for the current snapshot. |

## Decision owner and follow-up

The illustrative release owner records the outcome, artifact revision, snapshot identity, outstanding evidence, and review trigger. The data steward investigates quarantine and mismatched identities. The recovery owner checks the reader boundary and owns the recovery recommendation. The evaluator returns evidence and a decision for the scenario without executing a rollout or a recovery action.

Reopen the decision when either snapshot changes, the migration or reader changes, or an assumption or evidence source changes. In the equal-count case, reconcile against the expected source and rerun on corrected snapshots. In the rollback case, retain the stored data and investigate a forward fix or a separately rehearsed restore before making a new decision. A real deployment also needs evidence for persistence, concurrent writes, and restore from a representative backup. See [release and operations](../../guide/core/release-and-operations.md).
