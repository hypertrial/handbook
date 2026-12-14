# 19 · Independent Review

[Handbook index](../index.md)

## Objective and scope

This chapter guides decision owners requesting an assessment separate from authorship. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH19-R01 MUST.** Identify reviewer, independence, qualifications, artifact revision, criteria and findings.
- **CH19-R02 MUST.** Have an independent reviewer assess material fixes and record unresolved disagreements.
- **CH19-R03 SHOULD.** Independently review material risks and record the reviewer, criteria, findings and disposition. Document an exception and its authority when this default does not apply.

Independence can be technical, organizational or financial. Assign the level needed for the risk and record conflicts of interest rather than assuming role separation establishes domain expertise.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Agree scope and evidence access.
2. Inspect requirements and results.
3. Reproduce selected cases.
4. Return findings.
5. Record dispositions and recheck fixes.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- An implementer approves their own exception or silently closes a review finding.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The queue migration case compares source and target event identities and content. The equal-count fixture replaces an identity and yields a hold, while the new-region fixture blocks the modeled rollback. The release owner can use these observations for the supplied synthetic snapshots and reader model. See the [case](../../examples/queue-migration-release/README.md) and [evidence report](../../examples/queue-migration-release/report.md).

## References

[Related guidance](../core/independent-assurance.md) · [Assurance report template](../../templates/assurance-report.md)
