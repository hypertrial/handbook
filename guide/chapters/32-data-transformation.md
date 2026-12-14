# 32 · Data Transformation

[Handbook index](../index.md)

## Objective and scope

This chapter guides teams deriving output data from approved inputs. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH32-R01 MUST.** Specify transformation semantics, source versions, grain, units and null behavior.
- **CH32-R02 MUST.** Check identity and value invariants, determinism and invalid-input behavior within the declared domain.
- **CH32-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Define time zone, numeric precision, rounding and ordering semantics where they affect outputs. Preserve source lineage and compare changed values rather than relying only on row counts.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Freeze inputs.
2. Define an independent expected result.
3. Execute transformation.
4. Reconcile output and quarantine.
5. Test replay and corrections.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- An equal-count substitution changes a value while a row-count check passes.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The data-assurance case ingests synthetic queue events and compares accepted event identity and content. Its equal-count replacement control exposes a missing and extra identity. The reported result is bounded by the fixtures, oracle, and trusted inputs. See the [case](../../examples/data-assurance/README.md) and [evidence report](../../examples/data-assurance/report.md).

## References

[Related guidance](../tracks/data-assurance.md) · [Assurance report template](../../templates/assurance-report.md)
