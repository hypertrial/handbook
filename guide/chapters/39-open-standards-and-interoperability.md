# 39 · Open Standards and Interoperability

[Handbook index](../index.md)

## Objective and scope

This chapter guides teams exchanging data across formats, engines and catalogs. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH39-R01 MUST.** Name the standard edition, supported feature subset and any implementation-specific behavior.
- **CH39-R02 MUST.** Exercise writer-reader combinations and schema evolution using recorded fixtures and versions.
- **CH39-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Map support across the named storage, catalog and compute versions. Check format and protocol interoperability with executable fixtures and document unsupported features or semantic differences.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Select standard features.
2. Produce canonical fixtures.
3. Test each supported reader and writer.
4. Document differences and version boundaries.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A consumer interprets timestamps in a different timezone while parsing succeeds.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The data-assurance case ingests synthetic queue events and compares accepted event identity and content. Its equal-count replacement control exposes a missing and extra identity. The reported result is bounded by the fixtures, oracle, and trusted inputs. See the [case](../../examples/data-assurance/README.md) and [evidence report](../../examples/data-assurance/report.md).

## References

[Related guidance](../references.md) · [Assurance report template](../../templates/assurance-report.md)

[Apache Polaris documentation](https://polaris.apache.org/) describes the named technology or standard. Check the version applicable to the artifact under assessment.
