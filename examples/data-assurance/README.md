# Queue event data assurance case

This offline example follows synthetic queue events into a materialized state and evaluates a separate synthetic priority prediction dataset. The [report](report.md) records the observed checks. No records represent people or real jobs.

## Requirements and ownership

The event producer owns schema versions. Integer version 1 contains `event_id`, `job_id`, `event_type`, and a UTC `timestamp`. Version 2 adds optional `source_region`. Missing region becomes `unknown` in the canonical target. The producer must supply nonempty strings, full UTC timestamps in `YYYY-MM-DDTHH:MM:SS[.ffffff]Z` form with up to six fractional digits, and event types `submitted` or `completed`.

- **D1:** Exact duplicate identities are idempotent and late arrival is sorted by event time, using parsed UTC instants, with event ID as the tie-breaker.
- **D2:** Invalid records and every variant of a conflicting event identity are quarantined. The quarantine retains each original record and its reason. An operator investigates and replaces the conflicting input set with a corrected record before replay and release.
- **D3:** Reconciliation detects missing, extra, or changed event identities and differences in materialized job state. Equal counts alone cannot clear a release.
- **D4:** A repeated import and reordered backfill of the fixture yield the same accepted events and state.
- **E1:** Group recall includes counts and a 95% Wilson interval. Groups with fewer than 20 positive labels are insufficient. A difference over 10 percentage points between sufficient groups triggers review. Otherwise, if any observed group is insufficient or fewer than two groups are sufficient, the overall result is insufficient.
- **E2:** Total variation distance above 0.20 between two nonempty categorical windows triggers a screening review. An empty window is insufficient. Any nonempty size is accepted by this illustrative rule.

The pipeline owner may use the demonstration only for synthetic education and owns reconciliation. The data steward owns quarantine disposition, schema compatibility, and retention decisions. Source events are normalized to a canonical event map keyed by identity, then reduced by job ID. This in-memory illustration keeps no durable storage and defines no real retention period. A deployment needs a separately accepted retention policy and access controls.

## Run

From the repository root with Python 3.12 or 3.13:

```sh
python3 -m unittest discover -s examples/data-assurance -v
```

The checks cover a late event, an exact duplicate, replay, reordered backfill, and the known-bad fixtures in [fixtures.json](fixtures.json). The equal-count control removes `e2` and inserts `e4`, so count comparison alone misses the defect. The aggregate prediction case reports 96% recall overall while the west group has 60% recall. [predictions.json](predictions.json) uses compressed synthetic counts expanded into positive-label rows by the test.

The example compares the illustrative 0.10 gap and 0.20 drift thresholds using exact fractions from counts. Identical, below-threshold, and exactly-at-threshold values produce no alert if the sample is sufficient under the respective rule. The drift rule has no minimum nonempty sample size or window-completeness check. For example, one `east` observation followed by one `west` observation triggers review, but supplies little evidence about the population. Investigate sample size, completeness, selection, and uncertainty before interpreting the signal. A claim about changed predictive performance needs labeled evaluation. Intervals assume independent labeled cases and do not correct for selection, label errors, or multiple comparisons.
