# Assurance report: `<component>`

<!--
How to use: copy this file, fill every section, and delete these comments.
Write "none" or "not checked" rather than deleting a section. An empty section
is information. Use the evidence-kind words from AGENTS.md §1.1 exactly.
-->

## 1. Component

- **Artifact:** `<repo / path / module>` at `<commit or version>`
- **Language, toolchain, and versions:**
- **What it does (one sentence):**
- **Out of scope:** <!-- parts deliberately not examined -->

## 2. Specification

<!-- The properties claimed. Quote them precisely. Label any spec you wrote yourself as "assumed spec". -->

| ID | Property | Kind (functional / safety / liveness / security / performance) | Source (requirement, issue, assumed) |
|---|---|---|---|
| P1 | | | |

- **Representation invariants:**
- **Environmental assumptions** (input validity, threading, callers, platform):
- **Vacuity check:** <!-- Show premises have witnesses and relevant behavior is reachable. Include the result of a known-bad control where applicable. -->

## 3. Evidence

<!-- One row per (property, method). Keep outcome independent of evidence kind. Include bounds, an oracle and a reproducer or state what is missing. -->

| Property | Evidence kind | Outcome | Bounds / budget | Oracle or theorem | Reproduce with |
|---|---|---|---|---|---|
| P1 | | pass / fail / error / inconclusive / not run | | | |

### Tested and fuzzed behavior
- Test suites and oracles; coverage criterion and number; mutation score, if run:
- Property-based tests: generators and what they can't produce, case counts, seeds, discard rate:
- Fuzzing: harness, corpus, sanitizers, duration, executions, coverage, distinct crash buckets, stopping criterion:
- Skipped, xfailed, or flaky tests:

### Statically checked behavior
- Type system and known holes (`unsafe`, casts, `any`):
- Static analyzers: property classes, sound or unsound for them, findings and triage:

### Proved or model-checked properties
- Tool and version; partial or total correctness:
- Exact theorem statements or contracts (quoted):
- Model and its relation to the code; abstraction choices; bounds (if bounded):
- **Axiom and gap audit:** <!-- sorry / Admitted / axioms / assume / trusted specs; "none" if the audit was run and found none -->

## 4. Defects found

| ID | Found by | Reduced reproducer | Status | Regression test |
|---|---|---|---|---|

## 5. Trust and residual risk

- **Trusted computing base:** <!-- kernel, solver, VC generator, compiler, runtime, OS, external library specs -->
- **Assumptions not checked:**
- **Model boundary:** <!-- what the models and harnesses abstract away -->
- **Remaining proof obligations:**
- **Residual risks,** most significant first. Name the owner and review trigger for each decision-relevant risk:
- **Decision and owner,** if requested. Record the scope, conditions, and triggers for reopening it:

## 6. Summary: what exactly have we established, and under which assumptions?

<!--
Three to six sentences that a reader can rely on without the rest of the report.
Name each property with its evidence kind and bounds, then the main assumptions
and the main residual risk. No unqualified "verified", "correct", or "safe".
-->

---

### Example rows (bounded queue)

See the [filled bounded-queue report](../examples/bounded-queue/report.md) for a concrete oracle, a passing run, controls that the same oracle rejects, and an example decision.
