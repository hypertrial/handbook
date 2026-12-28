---
id: uniqueness-test
term: Uniqueness test
family: data
see: [primary-key, deduplication, not-null-test, grain]
---
Definition: A test that passes only when no two rows share the same values in a declared key or column set.

Example: Run against the raw feed:

```sql
SELECT order_id, COUNT(*) FROM orders_raw GROUP BY order_id HAVING COUNT(*) > 1;
```

It returns 4 keys, including `order_id` 7731 with count 3, so the test fails.
