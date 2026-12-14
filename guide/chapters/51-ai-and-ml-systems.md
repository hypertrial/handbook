# 51 · AI and ML Systems

[Handbook index](../index.md)

## Objective and scope

This chapter guides owners evaluating model behavior and operational controls. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH51-R01 MUST.** Define intended use, populations, data provenance, model version, evaluation metrics and decision thresholds.
- **CH51-R02 MUST.** Evaluate subgroup behavior and distribution changes and document uncertainty and deployment assumptions.
- **CH51-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Define model version, population, subgroup sizes, evaluation cutoff and threshold before assessment. A sampled evaluation supports conclusions only within its data and uncertainty limits.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Freeze data and model versions.
2. Define held-out evaluation.
3. Examine aggregate and subgroup outcomes.
4. Evaluate drift and human controls.
5. Record limitations.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- An aggregate score passes while a relevant subgroup misses its recall threshold.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The [synthetic data case](../../examples/data-assurance/README.md) assesses
subgroup recall and a categorical drift screen. One fixture has 192 correct
predictions among 200 positive labels overall, while the west subgroup has 12
correct among 20. The group gap triggers the example's review rule despite the
96% aggregate recall. A shifted window has total variation distance 0.5 and
triggers the illustrative 0.20 threshold. The [report](../../examples/data-assurance/report.md)
records these tested fixtures, insufficient-data handling and assumptions. The
observations are synthetic and do not establish deployed model performance or
population drift.

## References

[Related guidance](../tracks/ai-assurance.md) · [Assurance report template](../../templates/assurance-report.md)
