---
id: schema
term: Schema
family: data
see: [schema-evolution, schema-drift, primary-key, data-contract]
---
Definition: The formal description of a table's columns, including each column's name, data type, nullability and the keys that identify rows.

Example: The `payments` schema is `payment_id BIGINT NOT NULL`, `paid_at TIMESTAMP NOT NULL` and `amount_usd DECIMAL(12,2)`, with `payment_id` as its primary key.
