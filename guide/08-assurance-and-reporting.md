# 08 · Assurance strategy and reporting

← [AGENTS.md](../AGENTS.md)

## Scope

No single method answers "can we rely on this software?". This file covers how to combine methods around explicit claims and risks, how to keep evidence alive (runtime monitoring, CI, proof replay), and how to account for what remains trusted or unknown. It is the operational companion to the reporting rules in AGENTS.md §2 and the [assurance report template](../templates/assurance-report.md).

## What an assurance case establishes, and what it doesn't

- An assurance case is a structured set of claims, each backed by evidence of a named kind with stated bounds and assumptions. Its strength is that of its weakest load-bearing claim.
- It establishes what was checked, how, and under which assumptions. It does not establish anything about properties nobody stated.
- **Residual risk** is always non-zero. A good report makes it visible rather than hiding it in adjectives.

## Core definitions

**Verification plan**: A list of the properties that matter, the method chosen for each, the bounds or budget, and who or what checks the result. It is written before the work, so results can't redefine the goal.

**Risk-based planning**: Allocating verification effort by likelihood × impact of failure. Proof or model checking goes to the parts where a failure is catastrophic or hard to detect; tests and fuzzing go elsewhere.

**Requirements traceability**: A mapping from each requirement to the specs, tests, proofs, and results that cover it. Evidence cannot be credited to a requirement until its relation to that requirement is recorded and assessed.

**Evidence**: A record that supports a claim and can be re-examined, such as a test log, a proof file, or a documented review. A review record identifies the artifact and revision, reviewer, criteria, findings, and rationale. Executable evidence includes the inputs and environment needed to reproduce the check, or identifies what is missing.

**Trusted computing base (TCB)**: Everything whose correctness a result depends on but which was not itself verified: proof kernel, SMT solver, VC generator, compiler, runtime, OS, hardware, specs of external libraries, and the specification itself.

**Assumption audit**: A systematic listing of every assumption a result rests on (axioms, `assume`s, trusted specs, environment preconditions, model abstractions), each with a justification or a flag.

**Model boundary**: The line between what a formal model or harness represents and what it abstracts away (network, OS, other services, timing). Claims stop at the boundary.

**External dependency**: Code or services used but not verified here. Its behavior enters the analysis only through an assumed spec.

**Remaining proof obligation**: A stated claim not yet discharged: an admitted lemma, a VC that timed out, a property scheduled for a later phase.

**Residual risk**: The risk of failure that remains after all evidence is considered: from unchecked properties, bounded methods, weak oracles, TCB bugs, and spec errors.

**Runtime assertion / runtime monitor**: A check executed in production or testing that detects a violation when it happens: a single condition / a property over a sequence of events (often a temporal property compiled into an automaton). Monitoring detects violations; it doesn't prevent them unless paired with a recovery action.

**Regression automation / CI**: Running the verification suite (tests, fuzz regressions, proof replay, model checks) on every change, so evidence stays attached to the current artifact rather than an old one.

**Proof replay**: Re-checking proofs on each change and toolchain upgrade. A proof that no longer replays is no longer evidence.

**Reproducible environment**: Pinned tool versions, dependencies, seeds, and configuration (lockfiles, containers, Nix), so a result can be regenerated.

**Defect lifecycle**: A defect moves from reported to triaged, fixed, retested, and closed (with a regression test). A **test status report** summarizes where the suite and defects stand at a given time.

## How methods combine

| Question | Cheapest useful evidence | Stronger evidence |
|---|---|---|
| Does it handle the cases in the spec? | Unit and partition tests ([02](02-testing.md)) | Property-based tests with a reference model |
| Does it crash or hang on hostile input? | Fuzzing with sanitizers ([03](03-fuzzing.md)) | Static analysis for the bug class; a memory-safe language |
| Does a core algorithm meet its spec for all inputs? | Property-based tests | Deductive proof ([06](06-deductive-verification.md)) or proof assistant ([04](04-logic-semantics-types.md)) |
| Can a protocol or state machine reach a bad state? | Stateful tests | Model checking the design ([07](07-temporal-concurrent-certified.md)), then conformance tests linking model and code |
| Is it free of data races? | Race detectors under stress | Ownership types or a permission-based proof |
| Are the specs right? | Review with stakeholders; examples | Validation tests against real scenarios. Proof cannot answer this. |

Patterns that work well together:
- **Prove the core, test the boundary.** Proofs cover the algorithm; tests and fuzzing cover parsing, I/O, configuration, and integration, where the model ends.
- **Find before you prove.** Run tests and fuzzers first; proving something false wastes effort.
- **Check the checker's inputs.** Mutation analysis checks test strength; vacuity checks and deliberately broken variants check specs and proofs.
- **Turn every counterexample into a regression test**, whatever method found it.

## Easily confused

- **Evidence vs confidence**: an artifact that can be rerun vs a feeling. Reports carry the first.
- **Monitoring vs verification**: detecting a violation in one execution vs establishing absence over a class of executions.
- **TCB vs assumptions**: components trusted to be correct vs facts about inputs or the environment taken as given. Both go in the report, separately.
- **Passing CI vs verified**: CI shows the configured checks passed on this commit. It means exactly what those checks mean, no more.

## Other terms in scope

- **Planning and tracking:** verification plan; risk-based test planning; requirements traceability; test status report; defect lifecycle
- **Keeping evidence current:** runtime assertion; runtime monitor; regression automation; continuous integration (CI); reproducible environment; proof replay
- **Trust accounting:** assumption audit; trusted computing base; external dependency; model boundary; evidence; remaining proof obligation; residual risk

## Reporting notes

- Use the [assurance report template](../templates/assurance-report.md) for assurance reports beyond a one-line result. Use [assurance cases](core/assurance-cases.md) to organize the evidence behind a decision.
- Tie every claim to a requirement or a stated property. Untraced checks are reported as "additional checks", not as coverage of a requirement.
- List the TCB and the assumptions explicitly, even when they seem obvious. Readers decide what they're willing to trust.
- End with the answer to: **What exactly have we established about this software, and under which assumptions?**
