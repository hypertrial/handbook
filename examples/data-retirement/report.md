# Data retirement assurance report

## Component and assumed properties

Working tree based on commit `311007de33c02f4730f9cb58410d2d32c721b24d`. The [implementation](retirement.py) SHA-256 is `574c95b328e440baa04899b4a99e547fe7f4a7f513f32d7ab872e63ffd66e812`. The [test oracle](test_retirement.py) SHA-256 is `c947fc981cba4c03db668ad253dc53e78942a2c5405d258798bb6f3b189b8ec2`.

The [requirements](README.md#assumed-requirements) cover modeled access revocation RT-1, deletion from two tables with an exception RT-2, and transaction rollback on projection failure RT-3. The record classification and retained-record reason are assumed inputs to the synthetic decision.

## Evidence

On macOS 27.2.1 arm64, SQLite 3.53.1 and CPython 3.12.16 and 3.13.18 each ran:

```sh
python3 -m unittest discover -s examples/data-retirement -v
```

| Property | Evidence kind | Outcome, oracle and bounds |
|---|---|---|
| RT-1, RT-2 | tested | One consumer read three rows before retirement and was denied afterward. Primary and projection each held only retained `e2` and unrelated `e3`, matching their expected subject and value. The exception reason matched. |
| RT-1, RT-2 control | tested | A deliberately incomplete procedure revoked access and deleted `e1` from the primary but left it in the projection. The same retirement oracle rejected the result. |
| RT-3 | tested | A trigger rejected projection deletion. Exact contents of both tables, the active access row, and the retention row matched the starting state. The same oracle rejected an equal-count substitution in the primary table. |
| RT-1, RT-2 | tested | An unknown consumer caused the operation to raise and preserved the exact contents, access, and retention of the fixture. |

Each interpreter ran five tests with zero skips. Inputs are fixed and there are no random seeds or filtered cases. The test starts from a reachable active consumer and an existing non-retained record in both tables.

## Trust and decision

The Python runtime, SQLite, filesystem, fixture setup, access-check implementation, and test assertions are trusted. The consumer check models access within this example. It does not revoke real credentials or assess external endpoints. The two tables share one SQLite transaction. Backups, replicas, caches, integrations, and real retention obligations remain outside the evidence.

The illustrative data owner accepts deletion of `e1` from the two observed tables and records `e2` as retained for the fixture's stated reason. The service owner records the modeled consumer revocation. The retirement owner defers a real service retirement until each actual consumer and storage location, including backups and integrations, has its own disposition and evidence. Reopen when the retention rule, consumer inventory, storage or deletion workflow changes.
