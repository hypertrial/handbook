# 58 · Repository Assessment

[Handbook index](../index.md)

## Objective and scope

This chapter guides maintainers evaluating a repository against the handbook. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH58-R01 MUST.** Assess each applicable requirement against the named revision and record the requirement status, check results, linked waivers and decision separately under chapter 02.
- **CH58-R02 MUST.** Assign an owner, remediation and review trigger to each unresolved required obligation.
- **CH58-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Use the [repository assessment template](../../templates/repository-assessment.md) to assess the named revision against each applicable requirement and preserve the supporting observations. A justified exception needs an authorized owner and a review trigger, while missing evidence remains open.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Record scope and baseline.
2. Map applicable chapter requirements to artifacts.
3. Inspect evidence and controls.
4. Disposition findings.
5. Review and sign the assessment.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A missing required check is counted as satisfied because it has not reported a failure.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The queue migration case compares source and target event identities and content. The equal-count fixture replaces an identity and yields a hold, while the new-region fixture blocks the modeled rollback. The release owner can use these observations for the supplied synthetic snapshots and reader model. See the [case](../../examples/queue-migration-release/README.md) and [evidence report](../../examples/queue-migration-release/report.md).

## References

[Related guidance](../coverage.md) · [Assurance report template](../../templates/assurance-report.md)
