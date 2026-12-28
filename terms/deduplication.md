---
id: deduplication
term: Deduplication
family: data
see: [idempotency, uniqueness-test, primary-key]
---
Definition: The removal of repeated rows that share a business key, keeping one chosen version of each, such as the latest by update time.

Example: For `order_id` 7731, the 3 raw rows collapse to the one with the latest `updated_at`, with `ingest_seq` breaking ties:

```sql
SELECT d.order_id, d.status, d.amount_usd, d.updated_at
FROM (
  SELECT o.*, ROW_NUMBER() OVER (PARTITION BY o.order_id ORDER BY o.updated_at DESC, o.ingest_seq DESC) AS rn
  FROM orders_raw o
) AS d
WHERE d.rn = 1;
```
