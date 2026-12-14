# 21 · Continuous Integration

[Handbook index](../index.md)

## Objective and scope

This chapter guides maintainers automating repeatable gates. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH21-R01 MUST.** Run required shared checks against the candidate revision and fail required missing or inconclusive checks.
- **CH21-R02 MUST.** Document CI-only prerequisites and make selection of affected specialist checks conservative.
- **CH21-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Selection logic must distinguish no applicable lab from a selected lab that fails or cannot run. If the comparison base is unavailable, run all affected specialist checks conservatively.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Define job inputs and pinned tools.
2. Run shared commands.
3. Select affected checks.
4. Report each outcome.
5. Retain revision-bound results.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A selected specialist job is skipped and the gate reports success.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The FIFO case checks a theorem about the Lean sequential model and compares the Python implementation on 121 fixed traces. A newest-first control challenges the trace oracle. The model theorem and finite conformance observations support separate, scoped claims. See the [case](../../examples/queue-fifo-proof/README.md) and [evidence report](../../examples/queue-fifo-proof/report.md).

## References

[Related guidance](../08-assurance-and-reporting.md) · [Assurance report template](../../templates/assurance-report.md)
