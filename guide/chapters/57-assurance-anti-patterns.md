# 57 · Assurance Anti-Patterns

[Handbook index](../index.md)

## Objective and scope

This chapter guides reviewers identifying recurring weaknesses in claims and evidence. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH57-R01 MUST.** Identify any unsupported generalization, vacuous check, stale evidence or concealed exception before acceptance.
- **CH57-R02 MUST.** Record the consequence, counterexample and corrective evidence for each material anti-pattern.
- **CH57-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Common failures include count-only reconciliation, unchecked preconditions, stale results, model-to-code overclaim, self-approval and unexamined suppressions. Match each identified issue to a corrective check.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Read the property and decision.
2. Inspect the oracle and premises.
3. Challenge correspondence and freshness.
4. Demonstrate a control.
5. Track correction.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A deliberately defective implementation passes the only assertion in the suite.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The bounded-queue case checks FIFO order, capacity and rejection on 121 enumerated traces at capacity two and focused boundary cases. Its controls include deliberately defective queues. Read the report for exact observed outcomes and use the result only for the specified sequential model and executions. See the [case](../../examples/bounded-queue/README.md) and [evidence report](../../examples/bounded-queue/report.md).

## References

[Related guidance](../08-assurance-and-reporting.md) · [Assurance report template](../../templates/assurance-report.md)
