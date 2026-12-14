# 09 · Version Control

[Handbook index](../index.md)

## Objective and scope

This chapter guides maintainers relating source changes and evidence to a revision. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH09-R01 MUST.** Identify the exact revision under review and retain prior evidence with its original revision.
- **CH09-R02 MUST.** Review changes to contracts, code, dependencies and checks for evidence invalidation.
- **CH09-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Link evidence to an immutable commit where possible. For a working tree, identify the base revision and fingerprint every changed evidence-bearing file.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Record baseline and candidate.
2. Review the diff and ownership.
3. Run impacted checks.
4. Link decisions to commits.
5. Retain reproducible release artifacts.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- Evidence from a prior commit is presented as applying to changed code.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The queue migration case compares source and target event identities and content. The equal-count fixture replaces an identity and yields a hold, while the new-region fixture blocks the modeled rollback. The release owner can use these observations for the supplied synthetic snapshots and reader model. See the [case](../../examples/queue-migration-release/README.md) and [evidence report](../../examples/queue-migration-release/report.md).

## References

[Related guidance](../core/change-and-retirement.md) · [Assurance report template](../../templates/assurance-report.md)
