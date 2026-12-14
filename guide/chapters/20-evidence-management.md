# 20 · Evidence Management

[Handbook index](../index.md)

## Objective and scope

This chapter guides teams collecting and maintaining auditable assurance records. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH20-R01 MUST.** Bind evidence to its property, artifact and contract revisions, environment, method, assumptions, bounds and outcome.
- **CH20-R02 MUST.** Mark evidence invalid and bar its reuse when its provenance no longer matches the artifact, contract, dependency, data, environment, method or assumptions. Reopen affected claims and decisions as required by [CH27-R04](27-continuous-assurance.md#reassessment-triggers).
- **CH20-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Track code, specification, dependency, data and environment versions as distinct inputs. Protect earlier evidence from being overwritten when a subsequent run supersedes it.

### Provenance and retention

- **CH20-R04 MUST.** Retain attributable evidence identifying requirement IDs, exact artifact revision, contract and data versions, environment, method and configuration, expected and actual results, limitations and artifact location. Record retention owner and duration, including any applicable restrictions. Protect retained evidence from unauthorized alteration and preserve earlier outcomes when superseded.

- **CH20-R05 MUST.** Reuse evidence only when its provenance and validity match the artifact revision, contracts, input versions, configuration and relevant tool versions and no [invalidation trigger](27-continuous-assurance.md) has fired. Otherwise rerun the affected checks. Evidence provenance describes production of an artifact; its relevance and sufficiency for a claim require the argument in [chapter 02](02-assurance-operating-model.md).

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Create stable evidence identifiers.
2. Capture reproducible artifacts and trusted base.
3. Record decision linkage.
4. Monitor changes and preserve superseded records.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A report attributes results to a different source fingerprint than the one checked.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The queue migration case compares source and target event identities and content. The equal-count fixture replaces an identity and yields a hold, while the new-region fixture blocks the modeled rollback. The release owner can use these observations for the supplied synthetic snapshots and reader model. See the [case](../../examples/queue-migration-release/README.md) and [evidence report](../../examples/queue-migration-release/report.md).

## References

[Related guidance](../core/assurance-cases.md) · [Assurance report template](../../templates/assurance-report.md)
