# 03 · Fuzzing and failure analysis

← [AGENTS.md](../AGENTS.md)

## Scope

Fuzzing generates large numbers of inputs automatically and watches for failures: crashes, hangs, sanitizer reports, or violated assertions and properties. This file covers random, mutation-based, and coverage-guided (greybox) fuzzing; grammar-based and semantic input generation; and turning raw crashes into small, deduplicated, reproducible defect reports within a managed campaign.

## What fuzzing establishes, and what it doesn't

- **fuzzed**: for the stated harness, corpus, duration, and oracles, no failure was observed, or the listed failures were found.
- Fuzzing is only as good as its **oracle**. Without sanitizers or assertions it finds crashes and hangs, not wrong answers.
- Fuzzing never establishes absence of defects. Saturating coverage or a low estimated discovery probability is a **stopping criterion**, not a proof.
- A crash is a defect candidate until it **reproduces** outside the fuzzer and is triaged. A harness bug can produce crashes that the real program cannot.

## Core definitions

**Fuzzer**: A tool that generates inputs, runs the target on them, and detects failures. The **runner** executes one input; the fuzzer loops over many.

**Harness**: The code that connects fuzzer-produced bytes or structures to the target's API (e.g. `LLVMFuzzerTestOneInput`). What the harness doesn't call, the fuzzer can't test.

**Seed corpus**: The initial valid or interesting inputs that mutation starts from. A good corpus gets past early input validation.

**Mutation-based fuzzing**: Producing new inputs by applying **mutators** (bit flips, insertions, splices) to existing inputs. It mutates *inputs*, unlike mutation testing (see [02](02-testing.md)).

**Greybox (coverage-guided) fuzzing**: Mutation-based fuzzing that uses lightweight **instrumentation** to observe coverage and keeps inputs that reach new code. AFL and libFuzzer are examples.

**Power schedule / energy allocation**: How many mutations each corpus entry gets. Schedules such as AFLFast's give more energy to inputs on rarely exercised paths.

**Directed fuzzing**: Steering generation toward specific target locations (a patch, a suspected bug) using a **target distance** metric. AFLGo is an example.

**Context-free grammar**: A set of **productions** that rewrite **nonterminals** into sequences of terminals and nonterminals, starting from a **start symbol**. Grammar-based fuzzers expand it to produce syntactically valid inputs.

**Derivation tree**: The tree recording which productions generated an input. Structured mutation and reduction operate on it, not on raw bytes.

**Syntactic vs semantic validity**: Conforms to the grammar vs also satisfies cross-field constraints (checksums, lengths, declared-before-use). Inputs that are only syntactically valid often die in the target's semantic checks.

**Semantic constraint**: A condition over a derivation tree that valid inputs must satisfy. ISLa expresses these over a grammar.

**Grammar expansion coverage**: The fraction of grammar expansions (and, for **context coverage**, expansions in each context) that generated inputs have used. It measures input diversity, not program coverage.

**Delta debugging**: An algorithm that repeatedly removes parts of a failure-inducing input while the failure persists. It yields a **1-minimal** input: removing any single remaining part makes the failure disappear.

**Syntax-aware reduction**: Reduction over the derivation tree, e.g. **subtree replacement** with smaller alternatives, so every candidate remains well-formed.

**Crash signature / bucket**: A fingerprint of a failure (crash type plus top stack frames) used to group duplicates. Bucketing can merge distinct bugs or split one bug; say which signature was used.

**Fuzzing campaign**: A sustained, possibly **distributed**, fuzzing effort with aggregated coverage, triage, and tracking (e.g. with FuzzManager).

**Discovery probability / Good–Turing estimation**: An estimate of the chance that the next input discovers something new (a new path, a new crash bucket), from how many things were seen exactly once. It supports a stopping decision; it says nothing about bugs the fuzzer can't reach.

## Easily confused

- **Random vs mutation-based vs generation-based fuzzing**: inputs from scratch with no structure vs edits of existing inputs vs construction from a grammar or model.
- **Blackbox vs greybox vs whitebox fuzzing**: no feedback vs coverage feedback vs constraint solving over paths (symbolic or concolic; see [05](05-automated-reasoning.md)).
- **Crash vs timeout vs property violation**: a signal or sanitizer abort vs exceeding a time budget (a hang, or merely slow) vs a semantic oracle firing. Only the last finds wrong answers.
- **Reproducer vs regression case**: the input plus the command that triggers the failure now vs that input added to the test suite so the failure can't silently return.
- **Coverage plateau vs completeness**: the fuzzer has stopped finding new coverage vs everything has been tested. The first never implies the second.

## Other terms in scope

- **Basics:** runner; input domain; random input; input mutation; mutator; coverage feedback; greybox fuzzing; crash; timeout; AFL; AFLFast; AFLGo
- **Grammars:** terminal; nonterminal; production; start symbol; parser; unparser; probabilistic grammar; generator function; syntactic validity; semantic validity; constraint; ISLa; grammar inference; abstract syntax tree (AST); structured mutation
- **Domain-specific fuzzing:** API fuzzing; configuration interaction; test carving; call replay; GUI state machine
- **Triage:** failure-inducing input; reproducer; minimality; deduplication; defect report; retest; regression case
- **Campaigns:** distributed fuzzing; coverage aggregation; stopping criterion; residual risk; FuzzManager

## Reporting notes

- Report: target and harness, oracles enabled (which sanitizers, which assertions), seed corpus, fuzzer and version, wall-clock and CPU time, executions, final coverage, and the stopping criterion used.
- For each finding, give the reduced reproducer, the exact command, the crash signature, and whether it reproduces outside the fuzzer on the real build.
- Report counts as **distinct buckets**, with the bucketing method, not raw crash counts.
- Write "fuzzed for 6 h, no new crash buckets after hour 2", never "fuzz-clean" or "no bugs found" without the budget.
- If the harness skips inputs, catches exceptions, or stubs out parts of the target, list those exclusions. Unreachable code is unfuzzed code.
