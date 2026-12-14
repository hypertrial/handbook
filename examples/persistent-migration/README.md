# Persistent migration and backup restore

This offline SQLite case follows three synthetic queue events through an interrupted backfill and a declared backup point. The migration owner needs to know whether the target is replayable after the specified interruption. The recovery owner needs evidence that a restore returns the event identities, contents, and job states at the backup point.

## Assumed requirements

| ID | Property | Oracle |
|---|---|---|
| PM-1 | A process exiting after one insert inside an uncommitted transaction leaves previously committed data intact. | Reopen the database after the child exits with status 23 and compare the target with the explicit expected single-event state. |
| PM-2 | Two subsequent backfills of this fixed source yield the same three target events and job states. | Compare each backfill result with a separately stated expected list and state map. |
| PM-3 | A backup taken after the second backfill restores the three events and states at that point. A fourth event committed afterward is absent from the restore. | Back up to a separate file, then restore to a new file. Compare IDs, all stored fields, and materialized states with the explicitly expected backup-point snapshot. |

The equal-count control changes restored `e1` to `e9` without changing its payload or materialized job state. The same restore oracle rejects the altered identity. The example assumes event IDs do not acquire changed contents during replay. Its `INSERT OR IGNORE` does not detect a conflicting payload for an existing identity. Apply separate reconciliation before relying on a real backfill.

## Run

From the handbook root with Python 3.12 or later:

```sh
python3 -m unittest discover -s examples/persistent-migration -v
```

The tests create temporary files and clean them up. They use Python's SQLite backup API and an actual child-process exit before commit. The [report](report.md) records the observed run, bounds, and recovery decision. In a nested installation, first change into the copied handbook directory.

## Decision and limits

The recovery owner may use this result to assess a restore for the three-event fixture at the declared backup point. A deployment decision needs a separately exercised backup and restore in the actual environment, including its volume, transactions, concurrent writers, filesystem, backup retention, and recovery objectives. The migration owner reopens the evidence when the schema, data, backfill, backup method, or execution environment changes. No physical power failure or real service is represented.
