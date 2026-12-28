---
id: orchestration
term: Orchestration
family: data
see: [directed-acyclic-graph, retry, data-lineage, idempotency]
---
Definition: The scheduling, ordering, monitoring and retrying of pipeline tasks according to their dependencies, performed by a controller separate from the tasks themselves.

Example: Airflow schedules `orders_daily` at 02:00 UTC, runs `load_orders` only after `extract_orders` succeeds, and retries `load_orders` twice before paging on-call.
