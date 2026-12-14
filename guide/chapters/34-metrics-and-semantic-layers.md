# 34 · Metrics and Semantic Layers

[Handbook index](../index.md)

## Objective and scope

This chapter guides owners defining shared business measures. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH34-R01 MUST.** Version each metric definition including population, numerator, denominator, units, time zone and exclusions.
- **CH34-R02 MUST.** Check aggregation and comparison rules using independently calculated cases and explicit tolerances.
- **CH34-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Record currency units and rounding policies, including how residuals are allocated. Metrics used for decisions need a versioned definition and independent examples for denominators and aggregation.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Agree definitions with metric owners.
2. Specify permitted dimensions and denominator behavior.
3. Build examples.
4. Compare implementations.
5. Monitor changes.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A ratio is averaged across unequal groups instead of recomputing its weighted denominator.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The financial attribution case allocates integer minor units and reconciles per-record values and rounding residuals. Its defective control changes allocation while retaining a plausible aggregate. The result applies to the declared allocation rules and fixture. See the [case](../../examples/financial-attribution/README.md) and [evidence report](../../examples/financial-attribution/report.md).

## References

[Related guidance](../core/evidence-quality.md) · [Assurance report template](../../templates/assurance-report.md)
