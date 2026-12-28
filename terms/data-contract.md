---
id: data-contract
term: Data contract
family: data
see: [contract, schema-evolution, backward-compatibility, schema-drift]
---
Definition: A written agreement between a data producer and its consumers that fixes a dataset's schema, semantics, freshness and delivery guarantees, and the process for changing them.

Example: The `orders` producer publishes `order_id` as NOT NULL, `amount_usd` as DECIMAL(12,2) and a 6-hour freshness SLA; changing `amount_usd` requires two weeks' notice to the consumers named in the agreement.
