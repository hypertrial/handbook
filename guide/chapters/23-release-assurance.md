# 23 · Release Assurance

[Handbook index](../index.md)

## Objective and scope

This chapter guides release owners deciding whether evidence supports a candidate. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH23-R01 MUST.** Identify candidate revision, required gates, decision owner, residual risks and reopening triggers.
- **CH23-R02 MUST.** Keep the automated gate failing when a required check fails, is missing, errors or is inconclusive, and refer the operational decision to its authorized owner.
- **CH23-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Keep check results, requirement status and operational decisions distinct under [chapter 02](02-assurance-operating-model.md). A bounded waiver for an eligible requirement preserves the unsatisfied status and the failing gate. Non-waivable controls remain blocking.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Freeze the candidate.
2. Review requirements and gate outcomes.
3. Assess exceptions by authorized owners.
4. Record the release decision and operating conditions.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- Equal record counts conceal a replaced event and the rollout is allowed.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The queue migration case compares source and target event identities and content. The equal-count fixture replaces an identity and yields a hold, while the new-region fixture blocks the modeled rollback. The release owner can use these observations for the supplied synthetic snapshots and reader model. See the [case](../../examples/queue-migration-release/README.md) and [evidence report](../../examples/queue-migration-release/report.md).

## References

[Related guidance](../core/release-and-operations.md) · [Assurance report template](../../templates/assurance-report.md)
