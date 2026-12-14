# 11 · Contracts and Invariants

[Handbook index](../index.md)

## Objective and scope

This chapter guides designers specifying caller obligations and state properties. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH11-R01 MUST.** Specify preconditions, postconditions, state invariants and failure behavior at relevant boundaries.
- **CH11-R02 MUST.** Identify evidence for each caller obligation and retain assumptions that remain unverified.
- **CH11-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

For every precondition, identify the caller that establishes it and the evidence for that obligation. Show a reachable input satisfying the premise so the property cannot pass by vacuity.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Define the domain and permitted behaviors.
2. Enumerate invariants and invalid inputs.
3. Give witnesses for premises.
4. Map obligations to checks.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- An impossible precondition lets every tested or proved assertion pass vacuously.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The bounded-queue case checks FIFO order, capacity and rejection on 121 enumerated traces at capacity two and focused boundary cases. Its controls include deliberately defective queues. Read the report for exact observed outcomes and use the result only for the specified sequential model and executions. See the [case](../../examples/bounded-queue/README.md) and [evidence report](../../examples/bounded-queue/report.md).

## References

[Related guidance](../01-claims-and-specifications.md) · [Assurance report template](../../templates/assurance-report.md)
