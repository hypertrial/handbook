---
id: primary-key
term: Primary key
family: data
see: [uniqueness-test, not-null-test, grain, referential-integrity]
---
Definition: The column or columns declared to uniquely identify each row of a table and to contain no NULLs, a declaration that many warehouses record without enforcing.

Example: In `customers`, `customer_id` is declared as the primary key, but Snowflake treats that constraint as metadata only, so a uniqueness test on `customer_id` is still required.
