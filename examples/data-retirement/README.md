# Synthetic data retirement

A modeled queue-export consumer is retired for `subject-a`. The case checks revocation and deletion in an SQLite primary table and a projection table. All records and the retention exception are synthetic.

## Assumed requirements

| ID | Property | Oracle |
|---|---|---|
| RT-1 | The `queue-export` consumer can read before retirement and is denied afterward. | Exercise the modeled access check before and after retirement. |
| RT-2 | Non-retained `subject-a` data is removed from the primary and the projection. Retained `e2` and unrelated `e3` remain with their values. | Compare both complete tables with the separately stated expected rows and the exception with its stated reason. |
| RT-3 | If deletion from the projection fails, revocation and primary deletion are rolled back with it. | A SQLite trigger raises an error on projection deletion. Read the restored access state and primary row count. |

The same RT-1 and RT-2 oracle detects a deliberate control that revokes access and deletes from the primary while leaving the projection unchanged. An unknown consumer is rejected before any deletion. The retention entry is an illustrative decision, not an assertion that a real record must be retained.

## Run

From the handbook root with Python 3.12 or later:

```sh
python3 -m unittest discover -s examples/data-retirement -v
```

The tests use a temporary database and remove it afterward. See the [report](report.md) for the run and exact evidence limits. In a nested installation, first change into the copied handbook directory.

## Decision and limits

The data owner checks the deletion scope and retention reason. The service owner checks access revocation and the projection result. The retirement owner can record completion only for the exercised database and modeled consumer. Backups, replicas, caches, real credentials, and external integrations need separate inventory and evidence before a real retirement decision. Reopen when the retention rule, consumers, storage locations, or deletion workflow changes.
