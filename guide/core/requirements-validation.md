# Requirements validation

← [Handbook index](../index.md)

## Summary and when to use

Validation asks whether the intended behavior serves the need of its users and stakeholders. Use it before implementing a requirement, when the operating context changes, and when acceptance evidence exposes a mismatch. A [precise specification](../01-claims-and-specifications.md) makes behavior checkable and still needs validation against the need.

## Workflow

1. Identify affected users, operators, owners, and other stakeholders. Record the intended outcome and the environment, including dependencies and limits.
2. Write observable requirements with identifiers, boundary conditions, error behavior, and measurable quality targets. Distinguish stakeholder requirements from assumptions needing confirmation.
3. Walk through ordinary and adverse scenarios with stakeholders. Record conflicts, agreed decisions, dissent, and the person authorized to accept each requirement.
4. Map each requirement to an acceptance scenario and an oracle. Check that scenarios reach the stated preconditions, and record exclusions. Obtain agreement before using the scenario as evidence.
5. Version the accepted requirements and trace them to design, evidence, release decisions, and later changes. Revisit them when evidence or the environment challenges the assumptions.

## Worked example

In a hypothetical queue service, operations staff propose changing the maximum pending jobs from two to three to absorb bursts. For the agreed burst workload, the product owner and operators accept rejection rather than waiting and agree on requirement R1: with three pending jobs, submitting a fourth returns `full` and preserves the three pending jobs in order. A scenario supplies three distinct jobs and checks the fourth response and resulting order. Evidence that the service meets R1 remains to be collected. This scenario is separate from the [executable bounded-queue example](../../examples/bounded-queue/README.md).

The acceptance owner records the accepted R1 version and links the scenario to the [design](quality-and-design.md) and [assurance case](assurance-cases.md). An accepted scenario represents a decision, not evidence that the deployed service meets it.

## Evidence limits

Stakeholder review samples perspectives and scenarios. A passing acceptance scenario establishes behavior for that setup and run, subject to the oracle and environment. Record who participated, what they saw, unresolved conflicts, and when the decision needs revisiting. Use the [report template](../../templates/assurance-report.md) and [evidence rules](../../AGENTS.md) for results.

## References

[NASA-STD-8739.8B](https://standards.nasa.gov/standard/nasa/nasa-std-87398) describes NASA's lifecycle assurance scope, including independent verification and validation. Applicability to a project depends on its governing requirements. This chapter offers a general workflow and does not assert compliance.
