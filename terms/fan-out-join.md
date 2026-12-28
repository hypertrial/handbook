---
id: fan-out-join
term: Fan-out join
family: data
see: [grain, primary-key, referential-integrity, reconciliation]
---
Definition: A join that matches one row to several rows on the other side, multiplying rows so that sums and counts computed after it are inflated.

Example: Joining `orders` to `shipments` on `order_id` gives order 7731 two rows, one per parcel, so `SUM(orders.order_total)` counts its 120.00 twice and overstates the total by 120.00.
