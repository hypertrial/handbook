---
id: anomaly-detection
term: Anomaly detection
family: data
see: [data-observability, freshness, false-positive, control-total]
---
Definition: Automated flagging of metric values or volumes that depart from a statistical baseline built from history, without a pre-stated expected value.

Example: The `orders` row count for Sunday 2026-12-27 is 48,217 against a mean of 51,040 for the previous four Sundays, with standard deviation 1,130: a z-score of -2.5, beyond the monitor's threshold of 2, so it raises an alert.
