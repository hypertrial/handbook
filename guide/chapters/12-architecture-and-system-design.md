# 12 · Architecture and System Design

[Handbook index](../index.md)

## Objective and scope

This chapter guides engineers relating system structure to quality requirements. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH12-R01 MUST.** Record component boundaries, data flows, trust boundaries, dependencies and ownership.
- **CH12-R02 MUST.** Trace each material architecture decision to a measurable quality requirement and tradeoff.
- **CH12-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Include operational dependencies, external services and recovery paths in the system boundary. Record how the design is evaluated against workloads and quality targets, including decisions rejected on tradeoff grounds.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Draw the system and failure boundaries.
2. Identify quality scenarios.
3. Compare design options.
4. Record decisions, assumptions and evidence.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A capacity target is accepted without a representative workload or response limit.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The recovery case replays a simulated worker after interruption and duplicate delivery. The assertions compare acknowledged work and side effects, and controls introduce missing acknowledgments or duplicate effects. Timing and distributed infrastructure remain outside these fixed scenarios. See the [case](../../examples/reliability-recovery/README.md) and [evidence report](../../examples/reliability-recovery/report.md).

## References

[Related guidance](../core/quality-and-design.md) · [Assurance report template](../../templates/assurance-report.md)
