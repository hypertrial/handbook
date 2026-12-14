# 46 · Scientific Computing

[Handbook index](../index.md)

## Objective and scope

This chapter guides researchers linking computational results to scientific conclusions. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH46-R01 MUST.** Separate implementation correctness, model validity and inference in the analysis record.
- **CH46-R02 MUST.** Record calibration, parameters, seeds, environment, tolerances, sensitivity and reproducible input artifacts.
- **CH46-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Separate implementation correctness, model validity and conclusions. Record calibration, applicability, parameter sensitivity and nondeterminism alongside seeds and environment.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Document the hypothesis and model assumptions.
2. Validate implementation against a reference.
3. Rerun fixed inputs.
4. Assess calibration and uncertainty.
5. Review conclusions.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A perfectly reproducible computation applies a model outside its validated domain.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The scientific analysis case repeats a seeded computation against a declared tolerance and reference. Its defective control exercises the acceptance oracle. Reproducibility applies to the recorded inputs and environment and model validity needs separate evidence. See the [case](../../examples/scientific-analysis/README.md) and [evidence report](../../examples/scientific-analysis/report.md).

## References

[Related guidance](../core/evidence-quality.md) · [Assurance report template](../../templates/assurance-report.md)
