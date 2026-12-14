# 50 · Reliability and Performance

[Handbook index](../index.md)

## Objective and scope

This chapter guides owners establishing recovery and workload behavior. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH50-R01 MUST.** Specify service objectives, workload distributions, failure modes and measurement boundaries.
- **CH50-R02 MUST.** Exercise recovery and quantify performance under representative configurations with uncertainty and resource constraints.
- **CH50-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

State target percentiles, sample count and workload composition, as well as recovery objectives and data-loss bounds. Compare like configurations and record measurement uncertainty.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Define objectives and workload.
2. Inject faults and load.
3. Measure recovery and latency.
4. Compare with thresholds.
5. Record environment and limits.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A retried operation is acknowledged but its side effect is missing.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The recovery case replays a simulated worker after interruption and duplicate delivery. The assertions compare acknowledged work and side effects, and controls introduce missing acknowledgments or duplicate effects. Timing and distributed infrastructure remain outside these fixed scenarios. See the [case](../../examples/reliability-recovery/README.md) and [evidence report](../../examples/reliability-recovery/report.md).

## References

[Related guidance](../tracks/reliability-and-performance.md) · [Assurance report template](../../templates/assurance-report.md)
