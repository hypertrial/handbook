# 25 · Observability

[Handbook index](../index.md)

## Objective and scope

This chapter guides operators interpreting production signals against service claims. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH25-R01 MUST.** Define each signal, source, aggregation window, threshold and accountable responder.
- **CH25-R02 MUST.** Record monitoring blind spots and link alerts to a diagnosis and response path.
- **CH25-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

A signal needs a defined expected value and a test that the alert path is reachable. Account for absent telemetry and sampling bias before using observed metrics to support an availability claim.

### Runtime signal ownership

Record the signal's property, source, population, aggregation period, threshold, owner and response. Exercise signal production and the response path. Absence of telemetry is missing evidence under [chapter 02](02-assurance-operating-model.md); [chapter 42](42-data-observability.md) adds data-specific checks.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Identify failure modes.
2. Choose metrics, logs and traces.
3. Test signal reachability.
4. Exercise response and review false alerts.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A missing signal is treated as a healthy service rather than missing evidence.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The recovery case replays a simulated worker after interruption and duplicate delivery. The assertions compare acknowledged work and side effects, and controls introduce missing acknowledgments or duplicate effects. Timing and distributed infrastructure remain outside these fixed scenarios. See the [case](../../examples/reliability-recovery/README.md) and [evidence report](../../examples/reliability-recovery/report.md).

## References

[Related guidance](../tracks/reliability-and-performance.md) · [Assurance report template](../../templates/assurance-report.md)
