---
id: freshness
term: Freshness
family: data
see: [watermark, data-completeness, data-observability]
---
Definition: The lag between the current time and the newest data a dataset should hold, checked against an agreed threshold.

Example: The `orders_daily` threshold is 6 hours; at 06:20 UTC on 2026-12-28 the newest `order_ts` is 00:10 UTC, a lag of 6 hours 10 minutes, so the check fails.
