# 07 · Documentation and Knowledge

[Handbook index](../index.md)

## Objective and scope

This chapter guides authors preserving decisions and instructions for people and agents. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH07-R01 MUST.** Maintain a canonical topic page and link versioned decisions, contracts and reproducible instructions.
- **CH07-R02 MUST.** Identify document owners and reopen guidance when cited requirements or tool behavior change.
- **CH07-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Capture architecture decisions with their context, options, decision owner and review trigger. Preserve obsolete decisions as history with links to any superseding decision.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Find the authoritative topic.
2. Record context and decision.
3. Review links and sources.
4. Update indexes while preserving published anchors.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- An outdated copy silently conflicts with the approved contract.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The queue migration case compares source and target event identities and content. The equal-count fixture replaces an identity and yields a hold, while the new-region fixture blocks the modeled rollback. The release owner can use these observations for the supplied synthetic snapshots and reader model. See the [case](../../examples/queue-migration-release/README.md) and [evidence report](../../examples/queue-migration-release/report.md).

## References

[Related guidance](../references.md) · [Assurance report template](../../templates/assurance-report.md)
