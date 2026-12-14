# 16 · Software Testing

[Handbook index](../index.md)

## Objective and scope

This chapter guides engineers checking observed behavior against a concrete oracle. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH16-R01 MUST.** Associate each test with a property, input domain, oracle and expected outcome.
- **CH16-R02 MUST.** Exercise representative boundaries, failure behavior and known-bad controls where applicable.
- **CH16-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Choose unit, integration, end-to-end, property-based or fuzz methods to match the claim. Coverage records exercised structure while adequacy asks whether checks detect relevant faults.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Choose examples and partitions.
2. Create deterministic fixtures.
3. Compare observable state and effects.
4. Retain failing inputs as regressions.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A test asserts only equal counts and misses a substituted identity.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The data-assurance case ingests synthetic queue events and compares accepted event identity and content. Its equal-count replacement control exposes a missing and extra identity. The reported result is bounded by the fixtures, oracle, and trusted inputs. See the [case](../../examples/data-assurance/README.md) and [evidence report](../../examples/data-assurance/report.md).

## References

[Related guidance](../02-testing.md) · [Assurance report template](../../templates/assurance-report.md)

[Python unittest documentation](https://docs.python.org/3/library/unittest.html) describes the named technology or standard. Check the version applicable to the artifact under assessment.
