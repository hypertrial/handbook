---
id: grain
term: Grain
family: data
see: [primary-key, fan-out-join, record]
---
Definition: The level of detail one row of a table represents, such as one order line per order and product.

Example: `order_lines` has grain one row per order and product, so for 2026-12-27 its row count and its distinct (order_id, product_id) count both return 151,706; a lower distinct count would mean duplicate rows break the declared grain.
