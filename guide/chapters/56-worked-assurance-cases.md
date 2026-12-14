# 56 · Worked Assurance Cases

[Handbook index](../index.md)

## Objective and scope

This chapter guides decision owners assembling evidence and reasoning. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH56-R01 MUST.** Link each claim to a stated property, evidence, assumptions, counterevidence and decision owner.
- **CH56-R02 MUST.** Record failing and inconclusive outcomes independently and identify what evidence would change the decision.
- **CH56-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

A claim needs reasoning linking evidence to the intended decision and explicit assumptions. Record counterevidence and trace any remaining obligation to an owner.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Frame the decision.
2. Decompose claims.
3. Evaluate each evidence item and its limitations.
4. Record residual risk.
5. Decide and state triggers.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A matching count is used to support identity preservation despite a known replacement.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The queue migration case compares source and target event identities and content. The equal-count fixture replaces an identity and yields a hold, while the new-region fixture blocks the modeled rollback. The release owner can use these observations for the supplied synthetic snapshots and reader model. See the [case](../../examples/queue-migration-release/README.md) and [evidence report](../../examples/queue-migration-release/report.md).

## References

[Related guidance](../core/assurance-cases.md) · [Assurance report template](../../templates/assurance-report.md)
