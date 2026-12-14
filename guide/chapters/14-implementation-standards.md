# 14 · Implementation Standards

[Handbook index](../index.md)

## Objective and scope

This chapter guides implementers making changes that preserve approved behavior. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH14-R01 MUST.** Trace material code changes to requirements and preserve specified error behavior and caller obligations.
- **CH14-R02 MUST.** Review dependency, resource, concurrency and input-handling changes according to their risk.
- **CH14-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Inspect partial failure, retry, concurrent execution, data compatibility and trust boundaries where relevant. Record any assumptions introduced during implementation and trace them back to approved requirements.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Read the approved contract.
2. Make a scoped change.
3. Review error and recovery paths.
4. Run relevant checks and request independent review.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A malformed input mutates state even though the contract requires rejection without mutation.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The bounded-queue case checks FIFO order, capacity and rejection on 121 enumerated traces at capacity two and focused boundary cases. Its controls include deliberately defective queues. Read the report for exact observed outcomes and use the result only for the specified sequential model and executions. See the [case](../../examples/bounded-queue/README.md) and [evidence report](../../examples/bounded-queue/report.md).

## References

[Related guidance](../02-testing.md) · [Assurance report template](../../templates/assurance-report.md)
