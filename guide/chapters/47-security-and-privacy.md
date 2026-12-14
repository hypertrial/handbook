# 47 · Security and Privacy

[Handbook index](../index.md)

## Objective and scope

This chapter guides teams assessing access, misuse and personal data exposure. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH47-R01 MUST.** Define threat actors, assets, authorization boundaries and privacy properties for the stated deployment.
- **CH47-R02 MUST.** Exercise allowed and denied operations and record what identity, enforcement and audit components remain trusted.
- **CH47-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Declare the security and privacy properties at each trust boundary, then test positive and negative authorization with independently supplied identity. Document what is trusted about authentication, storage and logs.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Model entry points and data flows.
2. Specify access policy.
3. Test boundary cases and audit outputs.
4. Investigate findings and residual risk.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A forged tenant field grants access to another tenant's record.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The tenant privacy case checks owned and denied reads and inspects audit effects using synthetic tenant identities. Faulty cross-tenant access and audit payload controls should be rejected by the same oracle. Authentication and deployed logging remain open. See the [case](../../examples/tenant-privacy/README.md) and [evidence report](../../examples/tenant-privacy/report.md).

## References

[Related guidance](../tracks/security-and-privacy.md) · [Assurance report template](../../templates/assurance-report.md)
