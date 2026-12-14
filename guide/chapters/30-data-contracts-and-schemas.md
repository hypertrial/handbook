# 30 · Data Contracts and Schemas

[Handbook index](../index.md)

## Objective and scope

This chapter guides producers and consumers agreeing on meaning and compatibility. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH30-R01 MUST.** Specify grain, keys, fields, types, units, null meaning, time semantics and supported schema versions.
- **CH30-R02 MUST.** Check compatibility against named producers and consumers before accepting schema changes.
- **CH30-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Specify schema compatibility by producer and consumer version, including nulls, defaults, keys and evolution. Test semantic agreement as well as parser-level compatibility.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Write valid and invalid examples.
2. Version the contract.
3. Test constraints and evolution.
4. Quarantine violations.
5. Agree migration and deprecation.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A non-null identifier changes meaning across schema versions without a contract update.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The data-assurance case ingests synthetic queue events and compares accepted event identity and content. Its equal-count replacement control exposes a missing and extra identity. The reported result is bounded by the fixtures, oracle, and trusted inputs. See the [case](../../examples/data-assurance/README.md) and [evidence report](../../examples/data-assurance/report.md).

## References

[Related guidance](../tracks/data-assurance.md) · [Assurance report template](../../templates/assurance-report.md)

[Apache Arrow format documentation](https://arrow.apache.org/docs/format/) describes the named technology or standard. Check the version applicable to the artifact under assessment.
