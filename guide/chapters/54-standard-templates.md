# 54 · Standard Templates

[Handbook index](../index.md)

## Objective and scope

This chapter guides contributors recording repeatable project decisions and evidence. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH54-R01 MUST.** Use a versioned record identifying artifact, owner, scope, assumptions and acceptance decision.
- **CH54-R02 MUST.** Keep missing information explicit and trace each claim to its evidence and open obligations.
- **CH54-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Use the [assurance case](../../templates/assurance-case.md), [waiver](../../templates/waiver.md), [contract](../../templates/contract.md), [evidence](../../templates/evidence-record.md), [decision](../../templates/decision-record.md) and [repository assessment](../../templates/repository-assessment.md) templates to connect requirements to reproducible results. Record missing fields explicitly so they remain visible during review.

### Common assurance-case record

Use the [assurance-case template](../../templates/assurance-case.md) as the shared format for claims, argument, evidence, assumptions, counterevidence and decisions. The [waiver template](../../templates/waiver.md) records a bounded authorized exception while preserving the result and requirement status. Verification planning, evidence management and worked cases link these same records.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Select a template.
2. Fill the scope and property.
3. Attach evidence and its bounds.
4. Obtain independent review.
5. Record the decision and reopen conditions.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- An empty field hides an unknown precondition and the decision is marked complete.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The queue migration case compares source and target event identities and content. The equal-count fixture replaces an identity and yields a hold, while the new-region fixture blocks the modeled rollback. The release owner can use these observations for the supplied synthetic snapshots and reader model. See the [case](../../examples/queue-migration-release/README.md) and [evidence report](../../examples/queue-migration-release/report.md).

## References

[Related guidance](../../templates/assurance-report.md) · [Assurance report template](../../templates/assurance-report.md)
