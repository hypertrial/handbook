---
id: exactly-once-processing
term: Exactly-once processing
family: data
see: [idempotency, at-least-once-delivery, deduplication]
---
Definition: The observable outcome that each input message affects the result once, achieved by combining at-least-once delivery with idempotent or transactional writes, not by the transport alone.

Example: A replayed batch of offsets 8,950 to 9,001 is merged on `(kafka_partition, kafka_offset)`, so the 52 orders are stored once even though the messages were delivered twice.
