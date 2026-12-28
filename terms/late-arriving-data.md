---
id: late-arriving-data
term: Late-arriving data
family: data
see: [watermark, backfill, freshness]
---
Definition: Rows that reach a pipeline after the window covering their event time has already been computed or closed.

Example: A payment with `paid_at` 2026-12-27 23:50 reaches the warehouse at 2026-12-28 01:10, after the 2026-12-27 partition was published, so it is late and the 2026-12-27 revenue must be restated by a backfill.
