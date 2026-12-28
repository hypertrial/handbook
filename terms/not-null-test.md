---
id: not-null-test
term: Not-null test
family: data
see: [null-semantics, primary-key, uniqueness-test, schema]
---
Definition: A test that passes only when a declared column contains no NULL values across the rows it checks.

Example: `SELECT COUNT(*) FROM payments WHERE load_date = DATE '2026-12-27' AND amount_usd IS NULL;` returns 17, so the not-null test on `amount_usd` fails and the load is held.
