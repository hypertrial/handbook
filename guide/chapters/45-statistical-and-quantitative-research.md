# 45 · Statistical and Quantitative Research

[Handbook index](../index.md)

## Objective and scope

This chapter guides researchers evaluating statistical and predictive claims. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH45-R01 MUST.** Predefine populations, evaluation protocol, splits, outcome measures and uncertainty reporting.
- **CH45-R02 MUST.** Test leakage and look-ahead bias and distinguish statistical significance from practical conclusions.
- **CH45-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Use point-in-time inputs, out-of-sample splits and predefined protocols. Quantify uncertainty and sensitivity and separate an observed statistical association from a conclusion about practical value.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Record point-in-time inputs.
2. Define train and held-out periods.
3. Select metrics and uncertainty.
4. Evaluate fixed protocol.
5. Report sensitivity and limitations.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A feature uses a value published after the prediction cutoff and inflates apparent performance.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The backtesting case partitions observations by time and checks when features became available. Its leakage control uses information from after the prediction cutoff. Reported metrics apply only to the synthetic data and declared evaluation protocol. See the [case](../../examples/quantitative-backtesting/README.md) and [evidence report](../../examples/quantitative-backtesting/report.md).

## References

[Related guidance](../core/evidence-quality.md) · [Assurance report template](../../templates/assurance-report.md)
