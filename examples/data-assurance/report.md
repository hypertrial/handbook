# Assurance report for synthetic queue data

## Component and specification

Artifact is the working tree based on commit `0203f29`, with the following SHA-256 hashes:

- `assurance.py`: `b14f6a5355ecc0485778d6d7f3a3fbcd3c258698b62dc9f9adf946ee8c404bf0`
- `test_assurance.py`: `10b2e8815d1b8408f2d7e7e016fb4c92672a2d7c9cf4f089597bb4f49e0f38b3`
- `fixtures.json`: `9e5a390567e9cc4a732f90724a6a19bd78311447a0d432f22bae99e460242f53`
- `predictions.json`: `acf58e77198c4d993ccfbe9801ff01ebe7e8699096ba21f7e49be8715ecb6e4e`

The assumed properties D1–D4 and E1–E2 are stated in the [case contract](README.md#requirements-and-ownership). They describe sequential in-memory processing of synthetic data.

## Evidence

On macOS 27.2.1 arm64 with CPython 3.12.16 and 3.13.18, both runs of `python3 -m unittest discover -s examples/data-assurance -v` passed eight tests with zero skips. Each run used the standard library, the checked-in fixtures and the assertions as the oracle. There is no random seed or filtered generator.

| Property | Evidence kind | Outcome and bounds |
|---|---|---|
| D1, D4 | tested | One four-record input with three unique events, replay and reverse-order backfill produced the same map. The late completion and a separate fractional-second fixture are materialized in event-time order. |
| D2 | tested | An invalid timestamp and both originals for a conflicting ID were retained in quarantine. Reversal and correction preserved the expected outcomes. Six schema subcases checked malformed timestamps, invalid version types and a field from the wrong schema version. |
| D3 | tested | A target with three records, equal to the source count, exposed missing `e2`, extra `e4`, and a state mismatch. |
| E1 | tested | The 18/20 fixture produced a Wilson lower bound of approximately 0.69897. The 192/200 aggregate fixture triggered subgroup review, while 19 positive labels returned insufficient. Three additional comparisons exercised gaps of 5, 10 and 15 percentage points, with review only at 15. |
| E2 | tested | Stable windows yielded 0.0, a shifted window yielded 0.5 and a review alert, and an empty window returned insufficient. Distances 0.10, 0.20 and 0.30 produced a review alert only at 0.30. |

The malformed, conflict, equal-count replacement, subgroup gap, and shifted-window fixtures serve as known-bad controls. They demonstrate that the specified checks can observe these particular problems. Tests did not run against an external database, distributed worker, or production dataset.

## Trust, decision, and residual risk

The reviewer must trust CPython, the fixture labels, the test assertions, and the small reference calculations. UTC event timestamps and the lexicographic tie-breaker are assumed to provide the ordering required for this synthetic example. E2 is a screening rule that accepts any two nonempty windows. Small or incomplete windows can produce unstable signals, and a population-drift claim needs separate sampling and uncertainty evidence. A real pipeline needs evidence about producer clocks, state transitions, persistence, partial failures, and operational recovery.

For this illustrative release, the data steward accepts the healthy fixture and holds the controls for investigation. The steward reopens the decision when the schema, target transformation, population, or evaluation thresholds change. The checks are finite observations and do not establish statistical performance or conformance for any other dataset.
