---
id: acid
term: ACID
family: data
see: [snapshot-isolation, idempotency, exactly-once-processing]
---
Definition: The four transaction guarantees: atomicity (writes all apply or none do), consistency (constraints hold before and after), isolation (concurrent transactions do not interfere) and durability (committed writes persist).

Example: A transfer of 250.00 between two accounts commits both updates or neither:

```sql
BEGIN;
UPDATE accounts SET balance = balance - 250.00 WHERE id = 1;
UPDATE accounts SET balance = balance + 250.00 WHERE id = 2;
COMMIT;
```
