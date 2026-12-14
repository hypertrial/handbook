# 37 · Data Storage and Evolution

[Handbook index](../index.md)

## Objective and scope

This chapter guides maintainers evolving persistent stores. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH37-R01 MUST.** Specify snapshot, transactional, schema and partition assumptions for the store and deployed readers.
- **CH37-R02 MUST.** Test migrations and restore using actual data representations within an explicit recovery point.
- **CH37-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

For table formats, inspect snapshot isolation, concurrent commits, compaction, schema and partition evolution and access controls. Record catalog, reader and writer versions and the isolation each operation actually offers.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Inventory reader and writer versions.
2. Validate schema evolution.
3. Exercise interrupted migration and restore.
4. Compare canonical content.
5. Record compatibility.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- An older reader drops a field that was introduced after the rollback snapshot.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The lakehouse compaction case compares logical content before and after a snapshot rewrite. Its control changes content without changing the record count. The portable scenario and real-tool lab have distinct evidence boundaries documented in the report. See the [case](../../examples/lakehouse-compaction/README.md) and [evidence report](../../examples/lakehouse-compaction/report.md).

## References

[Related guidance](../core/change-and-retirement.md) · [Assurance report template](../../templates/assurance-report.md)

[Apache Iceberg documentation](https://iceberg.apache.org/docs/latest/) describes the named technology or standard. Check the version applicable to the artifact under assessment.
