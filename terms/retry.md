---
id: retry
term: Retry
family: data
see: [idempotency, at-least-once-delivery, orchestration, failure]
---
Definition: Running a failed operation again, typically after a delay, on the assumption that the failure was transient.

Example: Retrying `extract_orders` after HTTP 503 on attempt 1 returns 2,000 rows on attempt 2, 30 seconds later; the retry is safe only if the load is idempotent.
