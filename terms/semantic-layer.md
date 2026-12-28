---
id: semantic-layer
term: Semantic layer
family: data
see: [metric-definition, data-lineage, fan-out-join]
---
Definition: A layer of shared, governed metric definitions and join paths that BI tools and queries use instead of each writing their own SQL.

Example: The `revenue` metric compiles to the single `net_revenue` definition, so a BI tile and an analyst's notebook both return 86,004,113.40 for 2026-12-26.
