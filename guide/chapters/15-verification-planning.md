# 15 · Verification Planning

[Handbook index](../index.md)

## Objective and scope

This chapter guides assurance leads choosing evidence before execution. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH15-R01 MUST.** Create a versioned plan mapping each property to an oracle, method, bounds and required independence.
- **CH15-R02 MUST.** Record premises, coverage limits and acceptance thresholds before observing results.
- **CH15-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Set the execution budget, stopping criterion, input domain and acceptance threshold before running checks. Include a control that demonstrates the oracle can reject a representative violation.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Partition the artifact and risks.
2. Select methods and reference results.
3. Choose controls and budgets.
4. Assign owners.
5. Approve the plan.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A failing result causes the acceptance threshold to be weakened after execution.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The bounded-queue case checks FIFO order, capacity and rejection on 121 enumerated traces at capacity two and focused boundary cases. Its controls include deliberately defective queues. Read the report for exact observed outcomes and use the result only for the specified sequential model and executions. See the [case](../../examples/bounded-queue/README.md) and [evidence report](../../examples/bounded-queue/report.md).

## References

[Related guidance](../08-assurance-and-reporting.md) · [Assurance report template](../../templates/assurance-report.md)
