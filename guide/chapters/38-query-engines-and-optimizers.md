# 38 · Query Engines and Optimizers

[Handbook index](../index.md)

## Objective and scope

This chapter guides engineers verifying query transformations and cross-engine behavior. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH38-R01 MUST.** State the query semantics, input types, duplicates, nulls, numeric assumptions and ordering guarantees.
- **CH38-R02 MUST.** Compare rewritten queries against an independent oracle and report engine versions and observed domain.
- **CH38-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Test rewrite equivalence using an independent expected result, not cross-engine agreement alone. Include duplicate rows, nulls, casts, arithmetic and explicit ordering where the query uses them.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Construct boundary tables.
2. Evaluate original and rewritten plans.
3. Normalize only permitted representation differences.
4. Investigate disagreements and retain regressions.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A predicate moved across an outer join removes null-extended rows.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The SQL optimizer case compares a query and a proposed rewrite with an independent expected result. Its control changes handling of a boundary input such as a null or duplicate row. Engine observations apply to the reported query, inputs and versions. See the [case](../../examples/sql-optimizer-rewrite/README.md) and [evidence report](../../examples/sql-optimizer-rewrite/report.md).

## References

[Related guidance](../core/evidence-quality.md) · [Assurance report template](../../templates/assurance-report.md)

[Apache DataFusion SQL documentation](https://datafusion.apache.org/python/user-guide/sql.html) describes the named technology or standard. Check the version applicable to the artifact under assessment.
