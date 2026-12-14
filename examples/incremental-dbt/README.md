# Incremental dbt model

This case compares a latest-version incremental event model against a full rebuild at the same observation cutoff. Synthetic events include an update to an existing identity and a late arrival. The [report](report.md) separates the portable model from the dbt lab.

## Requirements

- **DB1** · Incremental results match a full rebuild over the same input and cutoff at event identity grain.
- **DB2** · A newer version replaces the prior event, late records appear, and a repeated run is idempotent.
- **DB3** · The oracle detects a retained stale value and refuses to reconcile a corrupted target.
- **DB4** · Backfill requires an explicit bounded observation window.
- **DB5** · Lineage accepts the recorded source, staged input, cutoff and output fingerprints and rejects a mismatch without writing.
- **DB6** · Incremental runs reject decreasing cutoffs or a missing prior watermark, and the dbt model rejects empty materializations.
- **DB7** · Incremental runs reject a source that omits a previously materialized version. Backfills reject windows that skip newly visible observations.

The case distinguishes `event_time` from `observed` arrival time. Event `c` has event time 1 and arrives at observation 3, after the initial cutoff 1. Previously materialized versions must remain present and unchanged in the source. The case assumes that `(observed, version)` uniquely orders versions for an identity and that the source represents the complete allowed event set. The data commands operate on isolated JSON outputs and the included CSV fixture. They do not access production data.

## Run

```sh
python3 -m unittest discover -s examples/incremental-dbt -v
HANDBOOK_PYTHON=python3.12 bash examples/incremental-dbt/lab/run.sh
```

The lab installs the pinned dbt and DuckDB versions in [requirements.txt](lab/requirements.txt) into a temporary environment and runs a real dbt seed, incremental model, repeated run, and full refresh. It needs Python 3.12, PyPI access, and compatible wheels. Pip resolves transitive dependencies during installation. Each successful incremental materialization records its cutoff on every row. The guard rejects a lower cutoff and inputs with no visible events, preserving that witness. Use an explicit full refresh to rebuild at an earlier cutoff. DuckDB, dbt, the Python runtime, fixtures, and the expected rows are trusted. The full input is re-read at each run so corrections are not filtered by an event-time watermark.

## Data commands

From this case directory, choose a private disposable directory for `WORK_DIR`:

```sh
make ingest WORK_DIR=/tmp/my-assurance-case
make validate-data transform reconcile lineage test-data test-incremental test-recovery WORK_DIR=/tmp/my-assurance-case
make backfill START=2 END=3 WORK_DIR=/tmp/my-assurance-case
```

`ingest` reads `SOURCE`, which defaults to the included synthetic seed. `transform` and comparisons use `CUTOFF`, defaulting to `3`. `transform` records the source and staged-data SHA-256, cutoff and output SHA-256. `lineage` compares these recorded values against the current source, staged input, requested cutoff and output, and returns nonzero without writing on mismatch. Backfill changes the output and invalidates that record until another transform. `backfill` applies visible versions through the inclusive `END` after checking that `START` does not skip any observation since the stored cutoff. It requires both `START` and `END` and rejects an existing target whose cutoff watermark is missing. Commands report errors with nonzero exit status. `test-recovery` tests model replay and idempotency using an in-memory rebuild. Production database crash recovery requires separate evidence.

The illustrative data owner accepts a matching synthetic run for this model and holds a mismatch. Reopen when event contracts, cutoffs, model, engine, or evidence change.
