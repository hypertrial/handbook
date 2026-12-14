# 28 · Software Retirement

[Handbook index](../index.md)

## Objective and scope

This chapter guides owners removing a service or data store. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH28-R01 MUST.** Define migration, access revocation, retention, deletion and recovery obligations at each affected boundary.
- **CH28-R02 MUST.** Verify scoped deletion and record authorized retained copies and their expiry.
- **CH28-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Inventory replicas, backups, projections and external recipients as separate boundaries. A retention exception requires an owner, scope, justification and expiry or review condition.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Inventory stores and downstream consumers.
2. Migrate and reconcile.
3. Revoke access.
4. Delete or retain by rule.
5. Verify each boundary and document residual copies.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A primary record is deleted while a modeled projection still exposes it.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The retirement case revokes modeled access and deletes a primary record and one projection while retaining a scoped exception. Its control leaves a projection behind. Backups and external integrations are outside the modeled stores. See the [case](../../examples/data-retirement/README.md) and [evidence report](../../examples/data-retirement/report.md).

## References

[Related guidance](../core/change-and-retirement.md) · [Assurance report template](../../templates/assurance-report.md)
