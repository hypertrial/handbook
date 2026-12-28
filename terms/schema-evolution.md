---
id: schema-evolution
term: Schema evolution
family: data
see: [schema-drift, backward-compatibility, data-contract]
---
Definition: A planned change to a table's schema, such as adding a nullable column, made through a versioned, announced and tested migration.

Example: The `orders` data contract moves from v2.3 to v2.4 by adding a nullable `channel` column, announced two weeks ahead and backfilled from the `web_sessions` table.
