# 41 · Data Lineage and Provenance

[Handbook index](../index.md)

## Objective and scope

This chapter guides owners tracking datasets and transformations used in decisions. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH41-R01 MUST.** Record dataset versions, source identities, transformation revisions and run identifiers for each published output.
- **CH41-R02 MUST.** Check that lineage refers to actual consumed inputs and captures relevant partitions and corrections.
- **CH41-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Lineage must identify the actual input dataset version, transformation revision, run and output partition. A claimed lineage record needs independent evidence that it corresponds to the executed job.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Identify source versions and execution.
2. Capture input and output identifiers.
3. Compare metadata with run observations.
4. Retain lineage through reprocessing.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A backfill publishes new data but its lineage still names the previous input window.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The [incremental dbt case](../../examples/incremental-dbt/README.md) records the
source and staged-input SHA-256, cutoff and output SHA-256 when its synthetic JSON
materialization runs. The `lineage` command compares them with current inputs and
output. The [report](../../examples/incremental-dbt/report.md) records a matching
case that passes and changed-source, cutoff and output controls that fail without
writing. The illustrative data owner accepts the matching synthetic record and
holds mismatches. The evidence relies on the local metadata and filesystem and
SHA-256 collision resistance. It does not identify a transformation revision or
run, cover actual dbt lineage, or establish correspondence with an external
orchestrator. Those fields and an independently attributable production run are
needed to satisfy this chapter for a real pipeline.

## References

[Related guidance](../tracks/data-assurance.md) · [Assurance report template](../../templates/assurance-report.md)

[OpenLineage documentation](https://openlineage.io/docs/) describes the named technology or standard. Check the version applicable to the artifact under assessment.
