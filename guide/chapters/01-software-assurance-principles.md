# 01 · Software Assurance Principles

[Handbook index](../index.md)

## Objective and scope

This chapter guides assurance owners evaluating confidence in a software decision. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH01-R01 MUST.** State the property, artifact revision, evidence method, assumptions and bounds for every claim.
- **CH01-R02 MUST.** Distinguish specification validation from conformance evidence in the decision record.
- **CH01-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Keep the acceptance claim narrow enough to identify a concrete artifact and property. Record whether an observed counterexample depends on the oracle or on assumptions about the environment.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Identify stakeholders and intended use.
2. Formulate claims and choose risk-proportionate evidence.
3. Collect results and state residual risk.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A passing command lacks an identified property and is treated as acceptance.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The bounded-queue case checks FIFO order, capacity and rejection on 121 enumerated traces at capacity two and focused boundary cases. Its controls include deliberately defective queues. Read the report for exact observed outcomes and use the result only for the specified sequential model and executions. See the [case](../../examples/bounded-queue/README.md) and [evidence report](../../examples/bounded-queue/report.md).

## References

[Related guidance](../01-claims-and-specifications.md) · [Assurance report template](../../templates/assurance-report.md)
