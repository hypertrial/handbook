# Assurance report for ai-generated software change

## 1. Component

- **Artifact:** Working tree based on commit `39c123456b3ff4f8bdd8ea9ae7f9bd9b43d00b9c`. The source and fixture fingerprints are SHA-256.
  - `candidate.py`: `5bce34b37d757ced638e3e9db4ffcd24426d0535fac6cd171ae4beac792e2b91`
  - `case.py`: `28da5be998bc8e600cb869b542ed4d87a405be9af844b1e5a735beb43c0d8405`
  - `contract.json`: `b4ebd7ba5f629ebdfb591ceb0a80a0824447db81d1e1c0fec5e430bb5a66334d`
  - `revision_gate.py`: `ffcdff1221d0b9bf0c7075012f47378b95cd3b42834245afbdd4bc1becc24390`
  - `scientific-contract.json`: `8642e4a8b8b59346e7331f5af42f37d82bbd39194f6a12c3385b6eaaa352f6a0`
  - `scientific_oracle.py`: `da15ab8f60d4de07b25fb9846613b5bd5ac0760c48f7a2c480b4b1f329096a2e`
  - `test_case.py`: `2160f18b2ee50cb77e1b25967ebeda7871a152dbd0fb22b935a15636d56530c6`
  - `test_revision_gate.py`: `fc4273e3a1d57efdcfe2b04bba26541fe69a2f7f8e19a7b234202c060cb8b4c9`
- **Language, toolchain, and versions:** CPython 3.12.16 and 3.13.18 for the recorded case replays, plus CPython 3.14.10 for the repository checks. The case uses the standard library on macOS 27.2.1 arm64. Static checks used Ruff 0.14.10 and mypy 1.19.1.
- **What it does:** Runs a trusted synthetic code candidate against approved concrete checks and binds the result to file hashes.
- **Out of scope:** Untrusted-code isolation, authenticated identities, tamper-proof evidence and real agent workflow enforcement.

## 2. Specification

The [case contract](README.md#assumed-contract) is an assumed specification for this illustrative fixture.

| ID | Property | Kind | Source |
|---|---|---|---|
| AC1 | The evaluator runs each of three approved concrete capacity checks against the candidate. Approval requires all checks to return the expected Boolean value. | functional | Assumed fixture contract |
| AC2 | The decision requires evidence for the current candidate bytes and the independently supplied approved contract hash. Changing either file makes earlier evidence unacceptable. | functional | Assumed fixture contract |
| AC3 | An independently supplied nonempty reviewer identity differs from the author identity. Self-approval is rejected. | functional | Assumed fixture contract |
| AC4 | Required checks exercise the candidate bytes with independent expected outputs. Incorrect or unavailable checks cannot proceed. | functional | Assumed scientific contract |
| AC5 | Passing evidence matches the current candidate, approved contract, checker, gate and interpreter. A separate protected `approve` decision binds the full receipt to the author and distinct reviewer. | functional | Assumed scientific contract |

- **Representation invariants:** The approved contract has a nonempty check list. Candidate and contract bytes remain stable during the evaluation.
- **Environmental assumptions:** The evaluator, approved hashes, actor identities, evidence receipt, separate reviewer decision, and candidate fixture are trusted inputs. The candidate executes directly with the invoking user’s authority.
- **Vacuity check:** The approved contract contains three reachable checks. The always-allow control fails the full-capacity check, and stale evidence, modified contract and self-approval controls are rejected.

## 3. Evidence

The following results use `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s examples/ai-generated-change -v` on macOS arm64 with CPython 3.12.16 and 3.13.18. Each run passed 11 tests with zero skips. Each row covers the stated concrete executions. All control outcomes below are expected rejections.

| Property | Evidence kind | Outcome | Bounds / budget | Oracle or theorem | Reproduce with |
|---|---|---|---|---|---|
| AC1 | tested | pass | Three fixed queue-capacity inputs executed as Python subprocesses. | Evaluator comparison outcomes were [True, True, True] for the healthy candidate and [True, True, False] for an always-allow candidate, which was held. | [Run](README.md#run) |
| AC2 | tested | pass | SHA-256 comparisons on copied candidate and contract files. | Changed candidate bytes and a changed contract were rejected; evaluating the changed contract against the original hash raised an error. | [Run](README.md#run) |
| AC3 | tested | pass | Two synthetic identity values. | Different supplied identities passed and a matching author and reviewer was rejected. | [Run](README.md#run) |
| AC4 | tested | pass | Actual scientific workflow bytes, three independently specified fixture scenarios, and one faulty change. | The healthy workflow returned three matching outcomes; the faulty replacement yielded [True, False, False] and held. | [Run](README.md#run) |
| AC5 | tested | pass | Two supplied reviewer identities, one alternate author, one revised candidate, incomplete or failing results, and missing, rejected, or stale approvals. | Only a current passing receipt with its matching independent approval proceeded. Changing the reviewer, author, receipt, or candidate held the decision. | [Run](README.md#run) |

### Tested and fuzzed behavior

- **Test suite and oracle:** 11 deterministic unittest methods use the supplied expected values and assertions. Coverage and mutation score were not measured. No random seed is used.
- **Property-based tests:** Not run. No generator, generated-case count, filter, or discard rate applies.
- **Fuzzing:** Not run. No fuzz harness, campaign budget, corpus, coverage, or crash count applies.
- **Skipped, expected-failing, or flaky tests:** None were reported in the recorded run. Flakiness was not investigated through repeated campaigns.

### Statically checked behavior

- **Type system and known holes:** Mypy 1.19.1 with `--check-untyped-defs` passed for this case. The case uses unannotated functions, whose parameters and returns can be treated as `Any`. This check does not establish the case properties.
- **Static analyzers:** Ruff 0.14.10 `check --target-version py312 --no-cache` passed for this case. Ruff is a configurable lint analyzer and provides no soundness guarantee for these functional properties.

### Proved or model-checked properties

- **Tool and version; partial or total correctness:** No proof or model checker was run. Neither partial nor total correctness is established by proof.
- **Exact theorem statements or contracts:** No theorem was checked. The assumed concrete properties are in Section 2.
- **Model and relation to code:** The decision receives trusted evidence and supplied identities. Hashes detect changes but do not authenticate actors or protect receipts. Execution is not sandboxed. Three sequential checks do not establish universal queue correctness.
- **Axiom and gap audit:** No proof or axiom audit was run. Assumptions and remaining obligations are listed below.

## 4. Defects found

| ID | Found by | Reduced reproducer | Status | Regression test |
|---|---|---|---|---|
| AC5 reviewer binding | Independent review | At `39c1234`, the same passing evidence proceeded with either of two distinct reviewer names. | The gate now requires an approval for the named author and reviewer and the exact receipt. | [Reviewer and evidence regressions](test_revision_gate.py) |

## 5. Trust and residual risk

- **Trusted computing base:** CPython, standard library, operating system, fixture contents, test assertions and reviewer-supplied expected values.
- **Assumptions not checked:** The evaluator, expected contract hash, actor identities, evidence receipt and candidate fixture are trusted inputs. The candidate executes directly with the invoking user’s authority.
- **Model boundary:** The decision receives trusted evidence and supplied identities. Hashes detect changes but do not authenticate actors or protect receipts. Execution is not sandboxed. Three sequential checks do not establish universal queue correctness.
- **Remaining proof obligations:** No proof was attempted. Real use needs authenticated identities and protected approval policy, tamper-evident provenance, sandboxing, independently maintained contracts, and broader behavior evidence.
- **Residual risks and owner:** Real use needs authenticated identities and protected approval policy, tamper-evident provenance, sandboxing, independently maintained contracts, and broader behavior evidence. The illustrative owner and reopening triggers are stated in the decision below.
- **Decision and owner:** The illustrative reviewer accepts the synthetic candidate for the three stated checks and holds each control. Reopen on changes to candidate, contract, evaluator, runtime, evidence or authority assumptions.

## 6. Summary: what exactly have we established, and under which assumptions?

AC1–AC5 were tested against the fixed queue and scientific fixtures. The tests held incorrect behavior, stale candidate bytes, contract drift, self-approval, and an absent, reused, or rejected reviewer approval. The evaluator, evidence, approved hashes, actor identities, and reviewer approval are trusted, and the candidate executes with the invoking user's authority.

## Assurance case for the scientific workflow change

**Claim and scope.** AC4 and AC5 concern the actual scientific-analysis `workflow.py` identified by its SHA-256 below, the checked-in scientific contract, the oracle and the gate. The claim covers only the three independently stated synthetic scenarios and the checks on evidence freshness and authority represented in the tests.

**Argument and evidence.** The independent contract lists expected split means 3.0 and 7.0 and expected leakage and empty-test outcomes. The checker loads the copied scientific workflow and compares its outputs with these fixed expectations. The gate binds evidence to candidate, contract, checker, gate and interpreter version. The explicit reviewer approval binds the author and reviewer to the SHA-256 of the entire canonical JSON receipt. A broken replacement returned matching outcomes [True, False, False] and held, then the repaired candidate passed after review. A missing checker and empty suite were inconclusive. Changing the candidate, criteria or receipt held the prior approval.

**Assumptions and counterevidence.** The authority supplies and protects the approved hashes, evidence, identities, and separate reviewer decision. The record-construction helper formats a supplied decision. Authentication and protection of that decision belong to the authority. The evaluator and operating system are trusted, and the candidate runs directly without sandbox isolation. The tests cover the supplied synthetic scenarios and the assumed authority boundary.

**Decision.** The simulated decision proceeds for the three stated scientific examples when all current checks pass and the independent reviewer explicitly approves that receipt. It holds for failed, missing or inconclusive checks, self-approval and missing, rejected, mismatched, or stale approvals. Reopen when the candidate, contract, checker, gate, interpreter or relevant assumptions change. On 2026-11-29, the handbook maintainer approved the revised case at `c6916d59c274d5b09972ae7f3d40e7f43c0ea714` for this instructional scope under the stated authority assumptions.

- **Scientific workflow SHA-256:** `2fdd71d62a922ddb09133c53126a45c01477ff3bac26d1d32a5b54d73c677feb`.
