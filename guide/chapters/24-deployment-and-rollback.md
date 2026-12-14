# 24 · Deployment and Rollback

[Handbook index](../index.md)

## Objective and scope

This chapter guides operators changing running systems while preserving recovery options. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH24-R01 MUST.** Declare deployment scope, health criteria, rollback trigger and responsible owner before rollout.
- **CH24-R02 MUST.** Establish whether rollback can read and preserve current persisted data before executing it.
- **CH24-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Evaluate the current persisted snapshot before rollback, including data created after rollout. Rehearse restoration separately and retain the operational decision even if deployment automation reports success.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Assess compatibility.
2. Rehearse deployment and recovery.
3. Stage the rollout.
4. Monitor health.
5. Decide rollback or forward repair on observed state.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A prior reader silently discards a newly stored field during rollback.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The queue migration case compares source and target event identities and content. The equal-count fixture replaces an identity and yields a hold, while the new-region fixture blocks the modeled rollback. The release owner can use these observations for the supplied synthetic snapshots and reader model. See the [case](../../examples/queue-migration-release/README.md) and [evidence report](../../examples/queue-migration-release/report.md).

## References

[Related guidance](../core/release-and-operations.md) · [Assurance report template](../../templates/assurance-report.md)
