# 43 · Data Governance

[Handbook index](../index.md)

## Objective and scope

This chapter guides stewards controlling data use and lifecycle. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH43-R01 MUST.** Document classification, approved use, owner, access rules, retention and deletion obligations.
- **CH43-R02 MUST.** Review authorization and retention exceptions against actual consumers and persisted copies.
- **CH43-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Map approved purposes to identities, retention periods and downstream copies. Verify that denied access and deletion apply at each declared boundary and record legal or policy assumptions separately.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Inventory data and owners.
2. Assign access based on purpose.
3. Retain decisions and expiry.
4. Audit usage.
5. Verify retirement across stores.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- An expired retention exception leaves a projection accessible to an unauthorized consumer.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The retirement case revokes modeled access and deletes a primary record and one projection while retaining a scoped exception. Its control leaves a projection behind. Backups and external integrations are outside the modeled stores. See the [case](../../examples/data-retirement/README.md) and [evidence report](../../examples/data-retirement/report.md).

## References

[Related guidance](../core/change-and-retirement.md) · [Assurance report template](../../templates/assurance-report.md)
