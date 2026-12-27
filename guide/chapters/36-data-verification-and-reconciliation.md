# 36 · Data Verification and Reconciliation

[Handbook index](../index.md)

## Objective and scope

This chapter guides data stewards deciding whether a dataset meets its contract. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH36-R01 MUST.** Compare identities and material content with an authoritative snapshot under a declared window and normalization rule.
- **CH36-R02 MUST.** Report missing, extra, changed and quarantined records separately with an owner and decision.
- **CH36-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Normalize only differences allowed by the contract. Compare content and identity in both directions, report quarantined records separately, and make the reconciliation window explicit.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Freeze source and destination versions.
2. Normalize under the contract.
3. Compute differences.
4. Investigate mismatches.
5. Approve or hold the affected use.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- Equal counts conceal a missing identity and an unexpected replacement.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The queue migration case compares source and target event identities and content. The equal-count fixture replaces an identity and yields a hold, while the new-region fixture blocks the modeled rollback. The release owner can use these observations for the supplied synthetic snapshots and reader model. See the [case](../../examples/queue-migration-release/README.md) and [evidence report](../../examples/queue-migration-release/report.md).

## References

[Related guidance](../tracks/data-assurance.md) · [Assurance report template](../../templates/assurance-report.md)

This chapter covers reconciliation of one dataset against another. For a data investigation, use the data-investigation terms of the [Hypertrial terminology standard](https://github.com/hypertrial/standards/blob/68bf77a622e01aaa9d52e3a656daf7895c0b6b0fd8040a669b8f0c003d43c8a3/standards/terminology.md).
