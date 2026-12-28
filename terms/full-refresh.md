---
id: full-refresh
term: Full refresh
family: data
see: [incremental-model, backfill, idempotency]
---
Definition: A rebuild that recomputes a table from all of its inputs and replaces the previous output entirely.

Example: `dbt run --full-refresh --select fct_orders` rebuilds `fct_orders` from all 7.3 million rows in `stg_orders` and replaces the existing table.
