---
id: column-level-lineage
term: Column-level lineage
family: data
see: [data-lineage, metric-definition]
---
Definition: Data lineage recorded for each output column, naming the input columns and expression that produce it.

Example: `revenue_daily.net_revenue` derives from `fct_orders.order_total` minus `fct_orders.refund_amount`, so renaming `refund_amount` shows impact on `net_revenue` alone.
