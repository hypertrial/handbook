# 33 · Analytics Engineering

[Handbook index](../index.md)

## Objective and scope

This chapter guides teams publishing analytical models for specific uses. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH33-R01 MUST.** Define model grain, dimensions, measures, owners and acceptable freshness.
- **CH33-R02 MUST.** Test join cardinality, filtering, null treatment and aggregations against a declared reference.
- **CH33-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Make model grain explicit before joining. Include cases with multiple matches and absent dimensions, then compare totals at both input and output grain.

### Incremental models

- **DATA-INCR-001 MUST.** Where a dataset or model is maintained incrementally, incremental results match a full rebuild using the same versioned inputs, cutoff and temporal policy. Declare keys, ordering, null semantics, numerical tolerances and allowed differences in the comparator. Exercise inserts, updates, deletes, duplicates, late arrivals, corrections and interrupted execution against independently expected business results. A mismatch, missing check or inconclusive evidence leaves the requirement unsatisfied. Changes to the transformation, source contract, input version, temporal policy, comparator or relevant execution environment reopen the claim. Finite fixture evidence supports only the exercised cases unless a wider argument is justified. Assign an owner and link retained evidence in the adopting repository's [requirement register](../adoption.md#requirement-register).

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Document source contracts.
2. Model transformations.
3. Create representative join and aggregation fixtures.
4. Compare results.
5. Publish lineage and caveats.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A many-to-many join multiplies revenue while all input rows remain present.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The incremental dbt case compares incremental results with a clean rebuild using identical input versions and cutoffs. Examine the late and corrected records and the defective incremental control. The comparison covers the supplied rows and configured engine. See the [case](../../examples/incremental-dbt/README.md) and [evidence report](../../examples/incremental-dbt/report.md).

## References

[Related guidance](../tracks/data-assurance.md) · [Assurance report template](../../templates/assurance-report.md)

[dbt documentation](https://docs.getdbt.com/) describes the named technology or standard. Check the version applicable to the artifact under assessment.
