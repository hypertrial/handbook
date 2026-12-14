# 52 · Safety-Critical Systems

[Handbook index](../index.md)

## Objective and scope

This chapter guides engineers developing software that controls hazards. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH52-R01 MUST.** Trace hazards to safety constraints, architecture, controls, evidence and accountable authority.
- **CH52-R02 MUST.** Record timing, environmental, hardware and independence assumptions and test control failure paths.
- **CH52-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Trace a hazard through its safety constraint to the actual control and verification artifact. Hardware, real-time behavior and regulatory acceptance need their own evidence.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Identify hazards and safe states.
2. Allocate constraints.
3. Build an assurance case.
4. Assess deadlines and failure controls.
5. Retain open certification obligations.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A watchdog activates after the maximum allowed deadline and is incorrectly accepted.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The watchdog case compares elapsed time against the declared threshold and includes a deliberately late control. Its simulated timing evidence covers the supplied execution model, with hardware timing and a real deployment remaining open. See the [case](../../examples/safety-watchdog/README.md) and [evidence report](../../examples/safety-watchdog/report.md).

## References

[Related guidance](../tracks/safety-critical.md) · [Assurance report template](../../templates/assurance-report.md)
