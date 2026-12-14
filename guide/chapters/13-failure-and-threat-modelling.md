# 13 · Failure and Threat Modelling

[Handbook index](../index.md)

## Objective and scope

This chapter guides teams identifying failure paths and adversarial actions. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH13-R01 MUST.** Record assets, actors, entry points, failure modes and assumptions for the stated system boundary.
- **CH13-R02 MUST.** Assign each material scenario a control, owner and verification or explicit unresolved risk.
- **CH13-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Include accidental failures, malicious actors and interactions between them. For each scenario, distinguish prevention, detection and recovery controls and check whether assumptions hold at the actual boundary.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Map data and authority.
2. Enumerate accidental and adversarial paths.
3. Prioritize consequences.
4. Test controls and revisit with architecture changes.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A cross-tenant read is authorized using tenant information supplied by the requester.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The tenant privacy case checks owned and denied reads and inspects audit effects using synthetic tenant identities. Faulty cross-tenant access and audit payload controls should be rejected by the same oracle. Authentication and deployed logging remain open. See the [case](../../examples/tenant-privacy/README.md) and [evidence report](../../examples/tenant-privacy/report.md).

## References

[Related guidance](../tracks/security-and-privacy.md) · [Assurance report template](../../templates/assurance-report.md)
