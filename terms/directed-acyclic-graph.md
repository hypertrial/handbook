---
id: directed-acyclic-graph
term: Directed acyclic graph
family: data
see: [orchestration, data-lineage, retry]
---
Definition: A graph of tasks or datasets with directed edges and no cycles, so its nodes admit a topological order in which each follows its upstream nodes.

Example: In `orders_daily`, `stg_orders` and `stg_customers` both feed `fct_orders`, which feeds `revenue_daily`; an edge from `revenue_daily` back to `stg_orders` would form a cycle, so the scheduler rejects the graph.
