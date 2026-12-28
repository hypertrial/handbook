---
id: data-lineage
term: Data lineage
family: data
see: [column-level-lineage, directed-acyclic-graph, orchestration]
---
Definition: The documented map of which upstream datasets, files and jobs each dataset was derived from, and how.

Example: `revenue_daily` traces to `fct_orders`, which traces to `stg_orders` and to the vendor file `orders_2026-12-27.parquet` loaded by run 9124 at 02:14 UTC, so a change to `stg_orders` flags `revenue_daily`.
