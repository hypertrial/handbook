---
id: referential-integrity
term: Referential integrity
family: data
see: [primary-key, not-null-test, reconciliation]
---
Definition: The guarantee that every non-NULL foreign key value in a child table matches a primary key value in its parent table.

Example: Zero orphan line items is expected; this query returned 14 on 2026-12-01, so 14 `order_items` rows reference orders missing from `orders`.

```sql
SELECT COUNT(*)
FROM order_items oi
LEFT JOIN orders o ON o.order_id = oi.order_id
WHERE oi.order_id IS NOT NULL AND o.order_id IS NULL;
-- 14
```
