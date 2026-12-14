# 26 · Incident Management

[Handbook index](../index.md)

## Objective and scope

This chapter guides responders containing failures and retaining learning. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH26-R01 MUST.** Record incident timeline, affected scope, decisions, evidence and communication owner.
- **CH26-R02 MUST.** Track corrective actions to owners and verify their effectiveness before closing them.
- **CH26-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Preserve relevant input, output and configuration revisions before cleanup. Record uncertainties in the incident timeline and verify remediation against the failure mode that caused the incident.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Detect and triage.
2. Contain the impact.
3. Preserve evidence.
4. Recover with a declared acceptance check.
5. Review root causes and follow up.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- An incident closes after service restart without checking data integrity.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The persistence case interrupts a SQLite backfill, reopens the database, replays it, and restores a declared backup point. Its equal-count substitution control tests the restore oracle. The scenario excludes representative production concurrency and external storage. See the [case](../../examples/persistent-migration/README.md) and [evidence report](../../examples/persistent-migration/report.md).

## References

[Related guidance](../core/operational-decisions.md) · [Assurance report template](../../templates/assurance-report.md)
