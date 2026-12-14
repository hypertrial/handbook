# Assurance report for Incremental dbt model

## 1. Component

- **Artifact** · This working tree was based on `2a862d1a06a2c10bf12492a0aafe31721717af82`. The following hashes identify the assessed files. The [case README](README.md) describes the behavior and environment.
- **Language and environment** · CPython 3.12.16 on macOS arm64, with lab tools described below.
- **Out of scope** · Real production systems and independent domain specialist approval.

| Artifact | SHA-256 |
|---|---|
| [model.py](model.py) | `8d781cf1d5b86117d43746a3ca3f10c1f404c34299ed02387c1f311a63fe09d6` |
| [test_model.py](test_model.py) | `12ca495446bbc284e774df084e65387dc5b44b2abf09eafbef1f8fc692afa435` |
| [data.py](data.py) | `ed9405b2b83c4317e0597a8097e1595b9b1512637174529bfc24aaceeb875daa` |
| [test_data.py](test_data.py) | `127b2f50177ea19130871e53b83a3bd33a4ba33374c03d1220f0d6adf78a12ab` |
| [Makefile](Makefile) | `66b7e223eb84e1461d98fff32efe9e4e35bfe577e9dec741f06ec6c6497182a8` |
| [lab/run.py](lab/run.py) | `3675384b9668f7f09a33222048412f535ef131f4ff5b8a458d60325f82f5c9f5` |
| [lab/run.sh](lab/run.sh) | `de789f67d5688486654c6cdd2b33dbfe645d590176f5a04b603fb417d8812c8a` |
| [lab/requirements.txt](lab/requirements.txt) | `a72d8af8a15eb2f5544506be7ffb079662fda65f4e62f8016e7edaaf86175f90` |
| [lab/project/dbt_project.yml](lab/project/dbt_project.yml) | `e1fb3b99b18908dd3e70e9507225ad61ca60125add50314ac5539e2a05e0f0f7` |
| [lab/project/models/events.sql](lab/project/models/events.sql) | `1740d0f030dd49cb762775f261c27ddd573d4f8d16b742f63f089e6ec66059fb` |
| [lab/project/seeds/input_events.csv](lab/project/seeds/input_events.csv) | `91e38d051c4da811852a8c4d34b7ed1da34c2dc3245617353924ac71dd30dcca` |
| [lab/project/macros/guard_cutoff.sql](lab/project/macros/guard_cutoff.sql) | `7b43455f0fa64ca44047bd5eef03778304786ab322447837853c1ce8697b17a2` |

## 2. Specification

The case requirements are assumed for the synthetic inputs and are stated in the [README](README.md).

| ID | Property | Kind | Source |
|---|---|---|---|
| DB1 | Incremental results match a full rebuild over the same input and cutoff at event identity grain. | Functional | Assumed case requirement |
| DB2 | A newer version replaces the prior event, late records appear, and a repeated run is idempotent. | Functional | Assumed case requirement |
| DB3 | The oracle detects a retained stale value and refuses to reconcile a corrupted target. | Functional | Assumed case requirement |
| DB4 | Backfill requires an explicit bounded observation window. | Functional | Assumed case requirement |
| DB5 | Lineage accepts the recorded source, staged input, cutoff and output fingerprints and rejects a mismatch without writing. | Functional | Assumed case requirement |
| DB6 | Incremental runs reject decreasing cutoffs or a missing prior watermark, and the dbt model rejects empty materializations. | Functional | Assumed case requirement |
| DB7 | Incremental runs reject a source that omits a previously materialized version. Backfills reject windows that skip newly visible observations. | Functional | Assumed case requirement |

- **Representation invariants and environmental assumptions** · The CSV is assumed complete for the chosen cutoff and `(observed, version)` is assumed unique per event. CPython, dbt, DuckDB, fixture construction, and expected rows are trusted. Concurrent ingestion, checkpoint interruption, production data, distributed execution, and other adapters are outside this evidence. The lineage gate assumes SHA-256 collision resistance and trusts the local metadata and filesystem. The recorded lineage describes this synthetic JSON materialization, not dbt or external orchestration.
- **Vacuity check** · The healthy fixture reaches the claimed behavior. The negative control described below reaches and fails the same comparison oracle.

## 3. Evidence

| Property | Evidence kind | Outcome | Bounds and oracle | Reproduce with |
|---|---|---|---|---|
| DB1, DB2, DB3, DB4, DB5, DB6, DB7 | tested | Pass for the fixed fixtures and controls described below | Concrete input values and assertions in the test and lab sources | `python3 -m unittest discover -s examples/incremental-dbt -v` and `HANDBOOK_PYTHON=python3.12 bash examples/incremental-dbt/lab/run.sh` |

### Tested and fuzzed behavior

DB1–DB7 were **tested** with CPython 3.12.16 on macOS arm64. Six portable tests passed, covering data commands, stale rows, lineage mismatches, missing watermarks, missing prior versions, and a backfill window that skips a newly visible event. The last two backfill failures leave work-directory files unchanged, and the complete window reconciles at cutoff 3. The lineage gate accepted matching source/staged/output digests and cutoff, rejected changed source, cutoff and output, and left recorded work-directory files unchanged on rejection. The dbt 1.9.6 and dbt-duckdb 1.9.6 lab with DuckDB 1.2.2 matched expected rows after cutoff 1 to 3, replay and full refresh. Row c has event time 1 and observation time 3. A reverse cutoff 3 to 1 failed without changing rows, and an initially empty cutoff failed. Removing a previously materialized source row caused the dbt guard to fail without changing any target columns. A stale-row control differed from expected rows.

The fixed input has four versions across three identities and the model requires a nonempty visible input. Every successful materialization records its cutoff on every row. Rebuild explicitly when a lower cutoff is needed. Direct dependencies are pinned, but pip resolves transitive dependencies. Recovery evidence covers portable replay and idempotency, without an interrupted database process. No fuzzing or property-based generator was run. No skips were reported in the portable suite.

### Statically checked behavior

Ruff 0.14.10 ran `.venv/bin/ruff check examples/incremental-dbt` and mypy 1.19.1 ran `.venv/bin/mypy --check-untyped-defs --ignore-missing-imports examples/incremental-dbt`. Unannotated values and missing dependency types can remain `Any`. These checks do not establish the behavioral properties. No other analyzer was run.

### Proved or model-checked properties

None. No formal proof, solver, or model checker was run. An axiom audit was not applicable to these tests.

## 4. Defects found

The deliberately faulty controls are described in the tested behavior above. They are retained in the case tests. No additional defect claim is made from this bounded run.

## 5. Trust and residual risk

- **Trusted base and unchecked assumptions** · The CSV is assumed complete for the chosen cutoff and `(observed, version)` is assumed unique per event. CPython, dbt, DuckDB, fixture construction, and expected rows are trusted. Concurrent ingestion, checkpoint interruption, production data, distributed execution, and other adapters are outside this evidence. The lineage gate assumes SHA-256 collision resistance and trusts the local metadata and filesystem. The recorded lineage describes this synthetic JSON materialization, not dbt or external orchestration.
- **Model boundary and remaining obligations** · The evidence covers the named local tools, fixed fixtures, and executions. Representative production behavior and independent domain review require separate evidence.
- **Decision, owner and reopening trigger** · The illustrative data owner accepts the fixed synthetic example and holds any mismatch. Production recovery needs an interrupted run and restart against its real storage and orchestration. Reopen when an assessed file, input, claim, environment, or assumption changes. Specialist approval is not recorded.

## 6. Summary

The [case requirements](README.md#requirements) were **tested** only on the inputs and configurations above. The tests and controls support the illustrative decision under the stated assumptions and trusted base. A broader decision needs evidence for the actual deployment and its operating conditions.
