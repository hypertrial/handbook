---
id: backward-compatibility
term: Backward compatibility
family: data
see: [schema-evolution, schema-drift, data-contract]
---
Definition: A property of a schema change under which the new schema can still read data written under the old schema without loss or error.

Example: Adding a nullable `orders.channel` keeps history readable, since a v2.4 query returns NULL for the 7.3 million rows written before June; renaming `amount` to `amount_usd` breaks queries that still select `amount`.
