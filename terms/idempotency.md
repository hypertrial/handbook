---
id: idempotency
term: Idempotency
family: data
see: [exactly-once-processing, at-least-once-delivery, deduplication, retry]
---
Definition: The property that applying an operation more than once leaves the target in the same state as applying it once.

Example: The `payments` load for 2026-12-01 ran twice and the table still holds 41,906 rows for that day, because the load is a keyed upsert:

```sql
MERGE INTO payments t
USING staging_payments s ON t.payment_id = s.payment_id
WHEN MATCHED THEN UPDATE SET amount_usd = s.amount_usd
WHEN NOT MATCHED THEN INSERT (payment_id, amount_usd) VALUES (s.payment_id, s.amount_usd);
```
