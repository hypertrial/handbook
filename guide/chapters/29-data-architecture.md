# 29 · Data Architecture

[Handbook index](../index.md)

## Objective and scope

This chapter guides data owners defining sources, state and trust boundaries. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH29-R01 MUST.** Document source systems, dataset grain, keys, ownership, transformations and downstream consumers.
- **CH29-R02 MUST.** Identify consistency, retention, authorization and recovery assumptions at each storage boundary.
- **CH29-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Represent grain and identities at every transformation boundary. Identify where source authority changes and distinguish an observed copy from the authoritative data required to reconcile it.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Map producers and consumers.
2. Define authoritative state and its identity.
3. Document lineage and failure domains.
4. Select evidence at each boundary.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- Two sources use different identities but their rows are combined as if they shared a key.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The data-assurance case ingests synthetic queue events and compares accepted event identity and content. Its equal-count replacement control exposes a missing and extra identity. The reported result is bounded by the fixtures, oracle, and trusted inputs. See the [case](../../examples/data-assurance/README.md) and [evidence report](../../examples/data-assurance/report.md).

## References

[Related guidance](../tracks/data-assurance.md) · [Assurance report template](../../templates/assurance-report.md)

[Apache Iceberg documentation](https://iceberg.apache.org/docs/latest/) describes the named technology or standard. Check the version applicable to the artifact under assessment.
