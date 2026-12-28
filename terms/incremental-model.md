---
id: incremental-model
term: Incremental model
family: data
see: [full-refresh, change-data-capture, backfill, idempotency]
---
Definition: A transformation that updates a table by processing only new or changed input rows since its last run and merging them into the existing output.

Example: A dbt model `fct_orders` materialized as incremental filters `updated_at` against the `MAX(updated_at)` of its own table and merges on `order_id`, so a nightly run reads 40,000 changed orders, not 7.3 million rows.
