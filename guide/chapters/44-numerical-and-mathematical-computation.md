# 44 · Numerical and Mathematical Computation

[Handbook index](../index.md)

## Objective and scope

This chapter guides engineers implementing numerical methods. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH44-R01 MUST.** Specify equations, input domains, units, boundary conditions, precision and acceptance tolerances.
- **CH44-R02 MUST.** Compare results to analytic or higher-precision references and investigate stability and convergence.
- **CH44-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Check precision, conditioning, convergence and stability against analytic or higher-precision references. Specify units, domain boundaries and tolerance before evaluating the result.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Define the problem and scale.
2. Select reference values.
3. Exercise boundaries and ill-conditioned inputs.
4. Measure errors and convergence.
5. Record platform limits.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- Catastrophic cancellation gives an inaccurate answer even though the program returns a finite number.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The scientific analysis case repeats a seeded computation against a declared tolerance and reference. Its defective control exercises the acceptance oracle. Reproducibility applies to the recorded inputs and environment and model validity needs separate evidence. See the [case](../../examples/scientific-analysis/README.md) and [evidence report](../../examples/scientific-analysis/report.md).

## References

[Related guidance](../09-advanced-topics.md) · [Assurance report template](../../templates/assurance-report.md)

[Python floating-point tutorial](https://docs.python.org/3/tutorial/floatingpoint.html) describes the named technology or standard. Check the version applicable to the artifact under assessment.
