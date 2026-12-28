---
id: row-count-check
term: Row-count check
family: data
see: [control-total, reconciliation, data-completeness]
---
Definition: A test that compares the number of rows in a table or partition with an expected count from an upstream system or a prior run.

Example: Run on 2026-12-27:

```sql
SELECT COUNT(*) FROM stg_orders WHERE load_date = DATE '2026-12-27';
```

It returns 48,217, but the vendor manifest lists 48,305 rows for that date, so the check fails by 88 rows.
