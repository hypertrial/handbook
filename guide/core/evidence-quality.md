# Choosing and interpreting evidence

[Handbook index](../index.md) · [Assurance cases](assurance-cases.md)

Evidence is useful when its oracle, scope, and relation to a decision are explicit. Use this page when a direct expected output is expensive to obtain, when measurements are statistical, or when an analysis or model must be connected to an implementation.

## Choose an oracle

1. Define the property, artifact, inputs and environmental assumptions. Select an independent expected result where one is available.
2. For **differential testing**, compare outputs from implementations, versions, or a reference model on the same input. Investigate disagreements against the specification. Agreement can miss shared faults, and disagreement alone does not identify the faulty implementation.
3. For **metamorphic testing**, specify how a justified input transformation constrains the outputs. For example, replaying an identical batch must preserve the accepted event map under the [data case contract](../../examples/data-assurance/README.md#requirements-and-ownership). A permutation property is valid only when the contract allows it. A weak relation can hold for an implementation that produces uniformly wrong outputs.
4. Exercise a known-bad variant and a valid witness where practical. Record the exact relation, source and transformed inputs, oracle, cases, and outcomes. See [testing](../02-testing.md) for coverage and mutation limitations.

## Interpret statistical evidence

State the target population, selection process, denominator, numerator, units, confidence level, and decision threshold before interpreting the sample. Report missing labels, correlations, and exclusions. Choose sample size from the precision and decision risk, including statistical power where a hypothesis test is planned. A confidence interval reflects the method's repeated-sampling behavior under its assumptions. It does not assign a probability to a fixed parameter after observing a particular interval.

Repeated measurements from the same subject or service may be dependent. Small or nonrepresentative samples, multiple subgroup comparisons, and adaptive threshold selection can invalidate a simple interpretation. A passing point estimate can coexist with uncertainty that crosses a decision boundary. In the [data case](../../examples/data-assurance/README.md), the Wilson interval and group denominators make a small sample visible. The synthetic fixtures are examples, not evidence about a deployed population.

## Triage static-analysis findings

Record analyzer name and version, rules, scan configuration, exclusions, dependencies, warnings and exit status. Reproduce a finding against the named revision and follow the data or control path to decide whether the stated scenario is reachable. Record an owner, disposition, rationale and a regression check for confirmed defects. Give suppressions a scope, justification, reviewer and review trigger. A clean report means the configured analysis emitted no findings in its scope. Its assurance depends on the analyzer's soundness claim, supported language features and assumptions. See [logic and types](../04-logic-semantics-types.md).

## Connect models and implementations

Write the model property and map initial states, inputs, transitions, outputs and failures to observable implementation events. Document scheduler, time, memory, environment and abstraction assumptions. Select traces covering normal and exceptional transitions, compare each observation to the allowed model behavior, and retain mismatches with a reproducer. If implementations are nondeterministic, accept any behavior permitted by the model and record how matching is decided.

A finite conformance run supports the comparison on those traces. A refinement proof or justified extraction can provide a broader correspondence under its own assumptions. A result about the model alone does not establish the implementation claim. The [bounded queue](../../examples/bounded-queue/README.md) compares concrete traces with a tuple oracle and identifies its finite bounds.

## Worked decision

A hypothetical supplier submits a new queue component with an analyzer report and an event-schema change. The reviewer checks the analyzer's excluded modules, then runs the data case's replay relation and identity comparison against the candidate fixture. A deliberately dropped identity must be observable before the reviewer relies on that check. The decision owner keeps the supplier's scope limitation in the [assurance report](../../templates/assurance-report.md), and defers claims for excluded modules until additional evidence is available.

## References

- [NIST Engineering Statistics Handbook, confidence intervals for proportions](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm) describes Wilson intervals and their assumptions.
- [NIST SSDF v1.1](https://csrc.nist.gov/pubs/sp/800/218/final) describes secure development practices, including reviewing and addressing vulnerabilities. The triage workflow here is illustrative.
