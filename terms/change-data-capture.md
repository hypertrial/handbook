---
id: change-data-capture
term: Change data capture
family: data
see: [incremental-model, backfill, full-refresh]
---
Definition: A method that captures a database's inserts, updates and deletes as ordered change events for downstream systems, commonly by reading its transaction log.

Example: Debezium reads the `orders` database's write-ahead log and emits `{"op":"u","before":{"status":"NEW"},"after":{"status":"SHIPPED"}}` for order 7731, which a MERGE applies to the warehouse copy.
