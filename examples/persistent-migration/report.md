# Persistent migration assurance report

## Component and assumed properties

Working tree based on commit `311007de33c02f4730f9cb58410d2d32c721b24d`. The [implementation](migration.py) SHA-256 is `c31ef1cb7d655ad8b44a44228beb67e1e6c31a1e89cdf7bd085a2070f39302e4`. The [test oracle](test_migration.py) SHA-256 is `1b68031e1f7df8b1673712ff3ca3158bbc95a0c839899a0777ab9e6aff70fe43`.

The [requirements](README.md#assumed-requirements) are PM-1, transaction interruption, PM-2, replay of the fixed input, and PM-3, preservation of the declared backup point. The source and expected state are assumed to represent the intended events.

## Evidence

On macOS 27.2.1 arm64, SQLite 3.53.1 and CPython 3.12.16 and 3.13.18 each ran:

```sh
python3 -m unittest discover -s examples/persistent-migration -v
```

| Property | Evidence kind | Outcome, oracle and bounds |
|---|---|---|
| PM-1 | tested | One child exited with status 23 after inserting `e2` in an uncommitted transaction. Reopening the database returned the previously committed `e1` only. The test checks complete rows and the job-state map. |
| PM-2 | tested | Two runs of the backfill yielded the same explicitly expected three rows and two job states. The test assumes fixed source contents and uses `INSERT OR IGNORE`. |
| PM-3 | tested | A backup taken after those backfills and restored into a fresh database contained exactly `e1`, `e2`, and `e3` and their expected states. A subsequently committed `e4` appeared in the live target and was absent from the restore. |
| PM-3 control | tested | Changing restored `e1` to `e9` preserved the count and state map. The same full-row restore oracle rejected it. |

Both interpreters ran two tests with zero skips. Inputs are fixed and there are no generated cases or random seeds. The fixture witnesses a successful restore and a detectable equal-count replacement.

## Trust and decision

The Python runtime, SQLite, filesystem, test expectations, and backup API are trusted for these results. The example observes one process exit, one transaction boundary, and one backup point. It does not exercise power failure, concurrent writes, corruption, backup retention, or an external database. Identity conflicts with changed payloads are outside the backfill's replay claim.

The illustrative recovery owner accepts the restore evidence for the stated three-event snapshot and defers a deployment decision until a representative restore is exercised. The migration owner reopens the case if the source contract or backfill changes. The recovery owner reopens it when the backup method, environment, or recovery objective changes.
