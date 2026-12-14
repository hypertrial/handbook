# Change control and retirement

← [Handbook index](../index.md)

## Summary and when to use

A change can invalidate evidence even when the affected test still passes. Assess impact whenever requirements, code, configuration, dependencies, environments, or operational assumptions change. Apply the same traceability through service retirement.

## Workflow

1. Identify the proposed change, owner, affected artifacts, dependencies, environments, and stakeholder needs. Record the currently accepted baseline.
2. Follow traces to claims, assumptions, tests, model boundaries, and release decisions. Classify evidence as still applicable, requiring reassessment, or missing, with a reason and owner.
3. Update the requirement and acceptance scenarios, review the design and changes, and collect the new evidence. Link records by revision so earlier decisions remain understandable.
4. Record approval or deferral, rollout and recovery plan, and conditions that reopen the decision. Include dependency and build provenance changes in the review.
5. For retirement, identify consumers and migration obligations, preserve required records, plan data retention and deletion with the responsible owners, revoke access when appropriate, and confirm completion against the retirement plan.

## Worked example

For hypothetical R1, the change from two to three pending jobs invalidates tests that only checked a full queue at capacity two. The owner updates the acceptance scenario, traces it to concurrent service tests and the release configuration, and retains the earlier evidence as the old baseline. Later retirement requires migration of pending jobs and confirmation from consumers before disabling the service. The owner records migration and retention decisions with the retirement evidence.

## Evidence limits

The [runnable data retirement case](../../examples/data-retirement/README.md) applies these principles to scoped data deletion, access revocation, and a retention exception. Its test oracle also rejects a stale downstream projection.

A traceability map supports impact analysis only for the relationships it records. Unknown dependencies and undocumented consumers need investigation. A retirement checklist reports completed actions and outstanding work, including what was not checked. Use the [assurance report](../../templates/assurance-report.md) and [evidence rules](../../AGENTS.md).

## References

[NASA-STD-8739.8B](https://standards.nasa.gov/standard/nasa/nasa-std-87398) describes assurance from conception through operations, maintenance, and retirement for its scope. [NIST SSDF v1.1](https://csrc.nist.gov/pubs/sp/800/218/final) describes secure development practices across an SDLC. The workflow here is illustrative and does not assert compliance.
