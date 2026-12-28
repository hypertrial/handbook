---
id: time-travel
term: Time travel
family: data
see: [snapshot-isolation, digest, reproducibility, partition]
---
Definition: Querying a table as it was at an earlier version or timestamp, using retained table history or transaction log.

Example: This query returns the 1,204,551 rows and 88,310,442.17 published that morning, even after a later correction, provided retention still covers that timestamp:

```sql
SELECT COUNT(*) AS row_count, SUM(amount_usd) AS total_usd
FROM payments TIMESTAMP AS OF '2026-12-27 06:00:00';
```
