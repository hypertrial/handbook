# Independent assurance and governance

← [Handbook index](../index.md)

## Summary and when to use

Independent assessment brings a perspective separate from the work being assessed. Use it for material risks, contested evidence, release decisions, and obligations that call for independent verification and validation. Independence can be technical, managerial, or financial, and the degree needed depends on the context.

## Workflow

1. Appoint an assurance owner and identify the decision maker, implementers, reviewers, and stakeholders. Record reporting lines, authority, scope, and conflicts of interest.
2. Agree on the properties, artifacts, environment, evidence access, and review criteria. Give the assessor enough information to examine the underlying requirement and evidence.
3. Assess requirements, design, results, assumptions, and traceability. Attempt reproduction where appropriate. Log findings with evidence, severity, owner, and status.
4. Return findings to the responsible owner, review material fixes independently, and document disagreements or accepted residual risks. The decision maker records the disposition and the conditions that reopen it.
5. Retain the assessment and its artifact revisions with the [assurance case](assurance-cases.md). Reassess when changes invalidate its scope.

## Worked example

For hypothetical R1, a reviewer who did not implement the capacity change inspects the accepted requirement, service test, and release configuration. The reviewer notices the integration test serializes submissions even though the deployment allows concurrent requests. The release owner records concurrent behavior as an open gap and requests evidence before accepting that part of the claim. The owner retains the review and subsequent test with the release decision.

## Evidence limits

Role separation alone does not establish assessor expertise or the absence of conflicts. Record who reviewed which version, their independence, methods, and remaining gaps. NASA's IV&V obligations apply only where adopted by the governing project requirements. The steps here are an illustrative workflow, not a certification procedure.

## References

[NASA-STD-8739.8B](https://standards.nasa.gov/standard/nasa/nasa-std-87398) describes assurance, software safety, and independent verification and validation across the NASA software lifecycle. See the [reporting rules](../../AGENTS.md) for evidence claims.
