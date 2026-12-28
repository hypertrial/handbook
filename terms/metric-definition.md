---
id: metric-definition
term: Metric definition
family: data
see: [semantic-layer, grain, fan-out-join, column-level-lineage]
---
Definition: The single written specification of a business measure, stating its formula, input columns, filters, grain and time basis.

Example: `net_revenue` is SUM(`order_total` - `refund_amount`) over `fct_orders` at one row per order, dated by `order_date` in UTC, excluding `status = 'TEST'`.
