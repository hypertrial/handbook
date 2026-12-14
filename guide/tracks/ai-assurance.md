# AI system assurance

[Handbook index](../index.md) · [Data assurance](data-assurance.md) · [Assurance cases](../core/assurance-cases.md)

Use AI assurance to decide whether a given model or agent configuration is suitable for a defined task. Include the user, intended decisions, affected groups, foreseeable failure consequences, and the point at which human judgment is required.

## Workflow

1. Establish intended use and unacceptable outcomes. Trace evaluation data and labels to the task and population. Separate development data from evaluation data and record exclusions.
2. Pin model, prompt, retrieval corpus, tool policy, and configuration. Define oracles for answer quality, citations, tool authority, disclosure, and escalation before running the evaluation.
3. Record task inputs, allowed effects, expected outputs, sample sizes, uncertainty, thresholds, and subgroup results. For an agent, inspect effects and application-level authorization as well as response text.
4. Identify the operational monitor, incident owner, and conditions for rerunning the evaluation. Reopen the decision when the model, prompt, corpus, policy, tool, or intended use changes.

## Evaluation example

For a hypothetical urgent-case classifier at revision R, assume an independently labeled evaluation set of 200 urgent cases drawn from the declared population. Record the number classified as urgent and the denominator. Require the lower bound of a two-sided 95% Wilson interval for recall to exceed 0.95, and assess subgroups under separately stated acceptance criteria. Report uncertainty and any missing labels. This is a proposed decision rule for the specified evaluation. Deployment suitability and intended clinical use require separate assessment.

The [synthetic subgroup example](../../examples/data-assurance/README.md) shows how aggregate recall can hide an observable group gap and how an insufficient sample is recorded.

## Offline agent decision case

The [offline agent case](../../examples/agent-assurance/README.md) replays fixed proposals through an application gate. Trace the actor, evidence identifier, tool action, approval and observed effect. An application should mediate every tool call, treat retrieved content as data, verify independent authority, minimize disclosure, and route unresolved or unsupported proposals for review. A change to the model, prompt, corpus, tools or policy reopens the assessment.

## Evidence limits

Benchmark results are scoped to their tasks, sample, scoring method, and configuration. Offline replay can exercise a policy and its effects at an application boundary. A model capability or deployment claim requires evidence for the actual model and environment.

## References

- [NIST AI RMF 1.0, AI 100-1 (2023)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10) gives voluntary risk management guidance.
- [NIST Generative AI Profile, AI 600-1 (2024)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) covers generative AI risks and actions.
