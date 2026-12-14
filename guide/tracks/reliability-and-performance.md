# Reliability, resilience, and performance

[Handbook index](../index.md) · [Quality and design](../core/quality-and-design.md) · [Release and operations](../core/release-and-operations.md)

Reliable service depends on behavior over time and under faults. Performance assurance relates workload, resources, and measured response to explicit targets. Use this track for capacity planning, deployment changes, recovery design, and performance regressions.

## Workflow

1. Define user-facing availability, correctness, latency, throughput, durability and recovery objectives with units and measurement windows. Include dependency boundaries and failure impact.
2. Characterize traffic mix, burst shape, data size and background work. Record load generation, environment, warmup, measurement and resource configuration.
3. Measure latency distributions, errors and resource use. Avoid treating an average as a tail-latency objective. Repeat and retain raw results.
4. Exercise representative faults, overload, failover and restore in a controlled environment. Specify injection duration and the observable recovery criterion. Coordinate the exercise with service owners.
5. Compare observations with objectives and decide on release or further evidence. Monitor the same indicators after release. Investigate changes in workload or failure modes.

Measurement describes the observed interval and workload. Availability estimates require assumptions about sampling, independence and representativeness. Long-tail events and changing dependencies can invalidate those assumptions.

## Hypothetical example

For service build R, a proposed load test sends 100 requests per second for 30 minutes and measures the fraction completing within 500 ms. If 99% of these requests meet the target with no error responses, the team may accept this as evidence for that workload on the stated staging hardware. It assumes traffic mix and payload sizes represent the targeted release. Peak bursts, a database failover and production variability require separate evidence. A deliberately delayed endpoint checks that the measurement detects a breach. No test was run for this example.

## References

- [Google SRE workbook, implementing SLOs](https://sre.google/workbook/implementing-slos/), objectives and measurement.
- [ISO/IEC 25010:2023 product quality model](https://www.iso.org/standard/78176.html), public summary of product quality characteristics.

## Executable case

The [persistent migration case](../../examples/persistent-migration/README.md) exercises actual SQLite transaction recovery and restores a separate database file at a declared committed point. Its report records the concrete interruption and recovery scope.

The [retry and migration case](../../examples/reliability-recovery/README.md) exercises a simulated lost acknowledgment, replay, rollback compatibility, and a seeded paired bootstrap on synthetic data. Its report identifies the limits of the simulation.
