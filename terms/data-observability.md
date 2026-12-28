---
id: data-observability
term: Data observability
family: data
see: [anomaly-detection, freshness, data-lineage, runtime-monitor]
---
Definition: Continuous monitoring of a pipeline's freshness, volume, schema and distribution, which surfaces breaks from the data itself rather than from downstream complaints.

Example: A monitor on `payments` alerts when the row count for a load date falls 40% below its 4-week median, when the newest `paid_at` is more than 6 hours old, or when the null rate of `amount_usd` rises from 0.1% to 9%.
