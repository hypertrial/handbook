---
id: at-least-once-delivery
term: At-least-once delivery
family: data
see: [exactly-once-processing, idempotency, deduplication, retry]
---
Definition: A delivery guarantee under which every message is received one or more times, so duplicates are possible but no message is lost.

Example: A consumer writes offsets 8,950 to 9,001 (52 orders) to the warehouse, crashes before committing those offsets, and on restart reads the same 52 messages again.
