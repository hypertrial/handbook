---
id: null-semantics
term: Null semantics
family: data
see: [not-null-test, referential-integrity, schema]
---
Definition: The rules a system uses to treat unknown or missing values in comparisons, aggregates, joins and grouping.

Example: In SQL, `NULL = NULL` is not true, so `WHERE refund_code <> 'X'` drops rows where `refund_code` is NULL, while `SUM(amount)` ignores NULL amounts and `COUNT(*)` counts them.
