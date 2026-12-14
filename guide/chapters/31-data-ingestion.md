# 31 · Data Ingestion

[Handbook index](../index.md)

## Objective and scope

This chapter guides teams importing records from external sources. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH31-R01 MUST.** Declare source scope, cursor or window, identity, delivery assumptions and quarantine behavior.
- **CH31-R02 MUST.** Check source-to-ingest completeness and duplicate handling against independently captured source evidence.
- **CH31-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Define how checkpoints advance relative to durable writes and quarantine. Recovery must account for duplicate delivery, late arrivals and source partitions that never arrived.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Capture source boundary.
2. Ingest a bounded batch.
3. Validate contracts.
4. Reconcile identities and content.
5. Replay after interruption.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A failed batch advances the cursor and permanently skips a source record.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The data-assurance case ingests synthetic queue events and compares accepted event identity and content. Its equal-count replacement control exposes a missing and extra identity. The reported result is bounded by the fixtures, oracle, and trusted inputs. See the [case](../../examples/data-assurance/README.md) and [evidence report](../../examples/data-assurance/report.md).

## References

[Related guidance](../tracks/data-assurance.md) · [Assurance report template](../../templates/assurance-report.md)

[dlt documentation](https://dlthub.com/docs/) describes the named technology or standard. Check the version applicable to the artifact under assessment.
