# 10 · Requirements Engineering

[Handbook index](../index.md)

## Objective and scope

This chapter guides stakeholders specifying intended use and acceptance. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH10-R01 MUST.** Give each requirement a stable identifier, owner, observable outcome and acceptance criterion.
- **CH10-R02 MUST.** Validate assumptions and representative scenarios with affected stakeholders before approval.
- **CH10-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Resolve ambiguous words such as timely, complete or authorized through measurable examples. Record conflicts and stakeholder acceptance separately from evidence that code satisfies the accepted requirement.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Identify users and boundaries.
2. Collect normal and adverse scenarios.
3. Resolve conflicts.
4. Write measurable criteria and map each to an oracle.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A scenario exercises a different operation from the agreed requirement.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The bounded-queue case checks FIFO order, capacity and rejection on 121 enumerated traces at capacity two and focused boundary cases. Its controls include deliberately defective queues. Read the report for exact observed outcomes and use the result only for the specified sequential model and executions. See the [case](../../examples/bounded-queue/README.md) and [evidence report](../../examples/bounded-queue/report.md).

## References

[Related guidance](../core/requirements-validation.md) · [Assurance report template](../../templates/assurance-report.md)
