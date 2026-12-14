# 42 · Data Observability

[Handbook index](../index.md)

## Objective and scope

This chapter guides data teams detecting quality and freshness changes. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH42-R01 MUST.** Define freshness, completeness and distribution signals with populations, windows and investigation thresholds.
- **CH42-R02 MUST.** Separate missing telemetry from healthy data and record owners for alerts and remediation.
- **CH42-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Use data-contract checks alongside distribution and freshness signals. Record baselines, minimum samples, alert thresholds and review owners so a silent or sparse stream cannot imply health.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Select signals tied to contracts.
2. Compute baselines and limits.
3. Inject missing and changed data.
4. Investigate alerts.
5. Review threshold performance.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A missing partition produces no metric and is interpreted as an on-time delivery.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The data-assurance case ingests synthetic queue events and compares accepted event identity and content. Its equal-count replacement control exposes a missing and extra identity. The reported result is bounded by the fixtures, oracle, and trusted inputs. See the [case](../../examples/data-assurance/README.md) and [evidence report](../../examples/data-assurance/report.md).

## References

[Related guidance](../core/evidence-quality.md) · [Assurance report template](../../templates/assurance-report.md)
