# Software verification: what we mean

For the twelve core commands, use the [offline Make v0.1.0 reference](guide/make-v0.1.0.md) and [chapter 06](guide/chapters/06-repository-interface.md). Read the adopting project's instructions for local commands, supported environments and justified exceptions.

For data investigations, which check a published dataset's stated numbers against its own records, the [Hypertrial terminology standard](https://github.com/hypertrial/standards/blob/68bf77a622e01aaa9d52e3a656daf7895c0b6b0fd8040a669b8f0c003d43c8a3/standards/terminology.md) governs the data-investigation terms. This handbook governs the general assurance terms: specification, property, invariant, formal verification, evidence kinds and check results.

Use this file when planning an assurance activity or reporting evidence. Load the relevant pages from the [handbook index](guide/index.md) on demand.

People and agents follow the same [operating model](guide/chapters/02-assurance-operating-model.md). Work within delegated scope, preserve approved requirements and evidence, and refer exceptions or missing gate evidence to the decision owner. See the [repository conformance map](guide/conformance.md) for the standard and its implementation.

For material assurance work, begin with [adoption](guide/adoption.md), record the profile and applicable [requirement IDs](guide/requirements.md), and use the [assurance case](templates/assurance-case.md) to connect each material claim to its argument, evidence, assumptions, counterevidence, and decision. CH02-R05 distinguishes check results, requirement status, and operational decisions. CH20-R04 and CH27-R04 govern evidence attribution and reopening.

## 1. What a verification claim is

Verification gathers evidence about whether a stated artifact meets a stated property. State the property, artifact and revision, evidence method, assumptions, and bounds. Record the outcome separately. Label assumed requirements and identify missing fields.

### 1.1 Evidence kinds

| Kind | Method and scope |
|---|---|
| **reviewed** | A reviewer examined a named artifact against stated criteria. Evidence rests on judgment. |
| **tested** | Concrete executions were judged by a stated oracle. Results cover those executions. |
| **property-tested** | A stated generator produced cases checked against a general property. Report the case count and generator limits. |
| **fuzzed** | A fuzzing harness exercised inputs against a stated oracle over a reported campaign. |
| **statically analyzed** | An analyzer examined the artifact under a stated abstraction and configuration. |
| **type-checked** | A checker evaluated the artifact against a stated type system. The guarantee depends on that system and its trusted base. |
| **solver-checked** | A solver checked a stated formula. Report `sat`, `unsat`, or `unknown` and the relationship of the encoding to the artifact. |
| **bounded model-checked** | A model checker evaluated a property within an explicit bound. |
| **model-checked** | A model checker evaluated a property over reachable model behavior under the stated semantics and assumptions. |
| **proved** (pen-and-paper) | A human-readable argument establishes a stated theorem under explicit hypotheses. |
| **proved** (machine-checked) | A proof checker accepted evidence for a stated theorem under the reported axioms and trusted base. |

Record findings, passes, failures, and inconclusive outcomes independently of method. A counterexample supports a defect claim when the oracle and correspondence to the artifact hold. Reproduce it on the claimed artifact where feasible.

## 2. Reporting rules (MUST)

1. Qualify words such as “verified”, “correct”, “safe”, “secure”, “proven”, and “works” with the property, artifact, evidence, assumptions, and bounds.
2. Use the evidence-kind names above. State the outcome separately.
3. Report absence of findings within the stated search budget. Include runs, time, seeds, and coverage when available.
4. State the relevant bounds, including domains, depths, configurations, and platforms. For filtered generation, report valid cases, discard rate, and excluded inputs.
5. Disclose gaps and the trusted base. Include admits, axioms, unchecked assumptions, suppressed warnings, skipped or expected-failing tests with reasons, and unverified dependencies. Lead with any assumption you added or spec you weakened. Treat a precondition as discharged only where the caller obligation has evidence.
6. Distinguish partial from total correctness where relevant. For concurrency, name the property, such as race freedom, deadlock freedom, functional correctness, or progress.
7. Check for vacuity. Show that the premises have witnesses and relevant behaviors or assertions can be reached. Where applicable, use a known-bad control and report what the oracle detects.
8. Distinguish checking conformance to the spec from validating that the spec meets the intended use.
9. Give the command, tool version, configuration, environment, and seeds as applicable. State what is missing and label the result “not reproducible as run” if the available record cannot reproduce it.
10. Name the evidence needed for claims still open.

Use the [assurance report template](templates/assurance-report.md) for assurance reports beyond a one-line result. The [reporting guide](guide/08-assurance-and-reporting.md) explains ways to combine evidence.

## 3. Distinctions agents commonly get wrong

- **Coverage and adequacy.** Coverage measures what was exercised. Adequacy concerns what faults the checks could detect.
- **Model and implementation.** State which artifact a result concerns. Confidence in transfer requires evidence of correspondence, such as refinement, extraction, or conformance tests.
- **Soundness and completeness.** For logical derivation, soundness relates derivations to truth and completeness relates truth to derivability. For an analyzer, use its documented guarantee and state which errors or reports it covers.
- **Solver outcomes.** Unsatisfiability of a negated condition establishes validity of that condition under the encoding. A satisfying model is a candidate counterexample. Unknown and timeout leave the obligation open.
- **Verification and validation.** One checks the specified property. The other asks whether it addresses the intended use.

## 4. Defaults when the user is vague

- State the property of interest and label any inferred specification.
- For yes or no questions, lead with the answer for the named property and assumptions, the counterexample, or “not established”.
- Start with the least expensive method likely to find a relevant defect. Report each property on the evidence it has.

## 5. Index

| Task | Read |
|---|---|
| Define or validate requirements | [Claims and specifications](guide/01-claims-and-specifications.md) · [Requirements validation](guide/core/requirements-validation.md) |
| Choose a test, analysis, or proof | [Method finder](guide/index.md#choose-an-evidence-method) |
| Interpret checks and review assumptions | [Assurance and reporting](guide/08-assurance-and-reporting.md) · [Assurance cases](guide/core/assurance-cases.md) |
| Make or revisit a release decision | [Release and operations](guide/core/release-and-operations.md) · [Runnable queue migration case](examples/queue-migration-release/README.md) |
| Check topic depth, available evidence, or open gaps | [Coverage and evidence map](guide/coverage.md) |
| Find specialist guidance and examples | [Handbook index](guide/index.md) |

For example commands, use the handbook bundle root, the directory containing this file and `examples/`. In the nested installation this is `docs/verification/`.
