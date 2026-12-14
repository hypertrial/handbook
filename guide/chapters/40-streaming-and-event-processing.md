# 40 · Streaming and Event Processing

[Handbook index](../index.md)

## Objective and scope

This chapter guides teams processing ordered or late event streams. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH40-R01 MUST.** Define event time, processing time, lateness, watermarks, ordering, delivery and replay semantics.
- **CH40-R02 MUST.** Test duplicate delivery, late events and restart behavior at the declared system boundary.
- **CH40-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Record watermark policy, event-time and processing-time semantics, lateness, ordering and replay. Define the delivery guarantee at the system boundary, including duplicate side effects.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Record source offsets and time semantics.
2. Inject late and duplicate events.
3. Restart at a checkpoint.
4. Reconcile final state and side effects.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A duplicate delivery repeats a side effect after the checkpoint has advanced.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The recovery case replays a simulated worker after interruption and duplicate delivery. The assertions compare acknowledged work and side effects, and controls introduce missing acknowledgments or duplicate effects. Timing and distributed infrastructure remain outside these fixed scenarios. See the [case](../../examples/reliability-recovery/README.md) and [evidence report](../../examples/reliability-recovery/report.md).

## References

[Related guidance](../tracks/reliability-and-performance.md) · [Assurance report template](../../templates/assurance-report.md)

[Apache Iceberg structured streaming documentation](https://iceberg.apache.org/docs/latest/spark-structured-streaming/) describes the named technology or standard. Check the version applicable to the artifact under assessment.
