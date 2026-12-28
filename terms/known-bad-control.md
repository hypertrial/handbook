---
id: known-bad-control
term: Known-bad control
family: standards
see: [oracle, vacuity]
standard: reporting#terms
---
Definition: A deliberately defective input or implementation that the oracle must reject, showing that the oracle can detect a violation.

Example: A copy of `sort_rows` that drops its last element is kept in `tests/controls/`. The oracle must reject it on every run, and the CI log shows the oracle failing on that control before the real suite runs.
