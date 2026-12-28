---
id: backfill
term: Backfill
family: data
see: [full-refresh, incremental-model, late-arriving-data, idempotency]
---
Definition: Reprocessing of a past period of data to correct, add or recompute its output after a logic change, a late arrival or a failed run.

Example: After a currency conversion fix, `daily_revenue` is backfilled for 2026-11-01 to 2026-12-27 by rerunning each of its 57 daily partitions with `INSERT OVERWRITE`, so each partition is replaced rather than appended.
