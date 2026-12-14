# Assurance cases and evidence

← [Handbook index](../index.md)

## Summary and when to use

An assurance case connects a decision to explicit claims, supporting arguments, evidence, assumptions, and unresolved concerns. Use it when several methods or teams contribute evidence, or when a release decision must remain understandable after the work is finished.

## Workflow

1. State the decision, artifact version, operating context, and top claim. Break the claim into independently assessable properties and link each to its source requirement.
2. Explain why the subclaims and assumptions would support the top claim. Identify model boundaries, dependencies, and potential defeaters such as an outdated configuration or an unrepresentative workload.
3. Link each subclaim to evidence with the method, outcome, version, oracle, assumptions, bounds, and reproducible command or record. Use the [report template](../../templates/assurance-report.md) for a consistent record.
4. Review gaps, conflicting evidence, and residual risks with the decision owner. Record the decision, owner, rationale, and conditions that trigger reassessment.
5. Revisit the case on changes to the artifact, dependency, workload, assumptions, or evidence. Preserve the prior case so the earlier decision remains auditable.

## Worked example

For hypothetical R1, the claim is that a specified service release rejects a fourth pending job without changing the existing order under the stated deployment configuration. The case links the accepted requirement, design, and a planned integration test to this claim. It records concurrent submissions and database failure as separate concerns until evidence addresses them. The release owner defers acceptance while the integration test remains unrun. The independent [bounded-queue example](../../examples/bounded-queue/README.md) illustrates component evidence and does not establish the behavior of this hypothetical service.

The [runnable queue migration case](../../examples/queue-migration-release/README.md) traces a different release decision from requirements through observed evidence. Its report shows how a missing identity holds rollout and how a later write reopens the decision by changing whether rollback would preserve data.

## Evidence limits

An argument is only as applicable as its assumptions, evidence, and connection to the deployed artifact. A planned test is not a result. State uncertainty and use the exact evidence kinds in the [agent rules](../../AGENTS.md). See also [assurance strategy](../08-assurance-and-reporting.md).

## References

[NASA-STD-8739.8B](https://standards.nasa.gov/standard/nasa/nasa-std-87398) describes a lifecycle approach to assurance. The case structure above is a general illustration, and does not assert conformity to the NASA standard.
