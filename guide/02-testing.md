# 02 · Testing

← [AGENTS.md](../AGENTS.md)

## Scope

Testing runs the artifact on chosen inputs and judges each result with an **oracle**. This file covers unit tests and oracles, specification-derived (black-box) tests, structural coverage and mutation analysis, property-based and model-based testing, and tests that cross component, network, UI, and performance boundaries.

## What testing establishes, and what it doesn't

- **tested**: the listed inputs behaved as the oracle expected. Nothing is established about other inputs.
- **property-tested**: a general property held on N generated inputs. The strength depends on the generator's distribution and on whether shrinking and seeds make failures reproducible.
- Coverage numbers say what was **executed**, not what was **checked**. Mutation scores estimate what would be **detected**.
- A failing test is strong evidence of a defect, provided the oracle is right and the test is not flaky. A passing suite is evidence only about what it exercises *and* asserts.

## Core definitions

**System under test (SUT)**: The unit, component, or system whose behavior a test judges. Everything else is environment or test double.

**Test oracle**: The mechanism that decides pass or fail for a test execution. Without an oracle, a test only checks "didn't crash".

**Expected-value oracle**: Compares the output with a precomputed exact answer.

**Heuristic oracle**: Checks a plausibility condition that should hold even when the exact answer is unknown (output is sorted, length preserved, total is non-negative).

**Consistency oracle**: Compares results across runs, versions, or independent implementations (differential and regression testing). It detects disagreement, not which side is wrong.

**Probabilistic oracle**: Judges a statistical claim over many runs of a randomized system (e.g. the distribution is uniform within tolerance). It has a stated false-alarm rate.

**Test double / stub / mock**: A stand-in for a real dependency. A **stub** returns canned answers. A **mock** also records interactions so the test can assert on them.

**State verification vs behavior verification**: Assert on the resulting state of the SUT vs assert on the calls the SUT made to its collaborators. Behavior verification couples tests to implementation choices.

**Flaky test**: A test whose outcome changes without any change to code or inputs (timing, ordering, shared state, network). A flaky failure is neither a pass nor a confirmed defect.

**Equivalence partition**: A class of inputs the spec treats the same way, so one representative is expected to stand for the class. **Category partition** systematically derives partitions per parameter and combines them.

**Boundary-value analysis**: Testing at and just beyond the edges of each partition (0, 1, max, max+1, empty, full), where off-by-one faults cluster.

**Combinatorial / pairwise testing**: Choosing test configurations so every combination of values for every *t* parameters (t = 2 for pairwise) appears at least once. It catches interaction faults with far fewer tests than the full product.

**Statement / branch (decision) coverage**: The fraction of statements executed / of decision outcomes (true and false) taken.

**Condition coverage**: Every atomic boolean condition inside a decision has taken both values. This does not imply branch coverage.

**MC/DC (modified condition/decision coverage)**: Each condition is shown to independently affect the decision outcome under a stated MC/DC variant. NASA describes MC/DC as part of DO-178B and DO-178C avionics guidance for Level A software. FAA AC 20-115D recognizes DO-178C as one acceptable means of demonstrating compliance in its stated certification context. Consult the applicable standard and authority for the project's obligations. [NASA coverage presentation](https://ntrs.nasa.gov/api/citations/20230003766/downloads/On%20Test%20Coverage%20and%20Beyond.pdf) · [FAA AC 20-115D](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf)

**OMC/DC (observable MC/DC)**: A research extension of MC/DC that requires the effect of a decision assignment to propagate along a non-masking path to a variable monitored by the test oracle. Apply the definition in the paper when using its metric. [Whalen et al., ICSE 2013](https://orbilu.uni.lu/handle/10993/10970)

**Reachability / observability**: To detect a fault, a test must execute it (reach), cause a wrong state (infect), and carry that state to something the oracle checks (propagate, observe). Coverage measures only the first step.

**Test adequacy**: A criterion for when a test suite is "enough", e.g. 100 % branch coverage or a mutation score threshold. Adequacy criteria are proxies for fault detection.

**Mutation testing**: Making small syntactic changes to the **program** (mutants) using **mutation operators** (flip `<` to `<=`, delete a statement). A test suite **kills** a mutant if some test fails on it. **Surviving** mutants point to missing tests or weak assertions.

**Equivalent mutant**: A mutant that behaves identically to the original on every input, so no test can kill it. Equivalent mutants must be excluded from the score, and identifying them is undecidable in general.

**Mutation score**: Killed mutants ÷ (total mutants − equivalent mutants).

**Property-based testing (PBT)**: Stating a property that should hold for all inputs in a domain, generating many inputs, and checking each one. Examples are QuickCheck, Hypothesis, and QuickChick.

**Generator**: Code that produces random inputs from a domain, often built with **generator combinators**. Its distribution determines what PBT can find. **Sized** and **biased** generation steer it toward small or interesting cases.

**Precondition filtering vs constrained generation**: Discarding generated inputs that fail a precondition (simple, but can discard almost everything) vs generating only valid inputs by construction.

**Shrinking**: After a failure, searching for a smaller input that still fails, so the counterexample is understandable.

**Reference model / stateful test**: A simple, obviously correct model run alongside the SUT on random operation sequences, with outputs compared after each **state transition** (model-based testing).

**Algebraic law / round-trip property**: Properties stated as equations between operations (`reverse(reverse(xs)) == xs`; `decode(encode(x)) == x`).

**Regression test**: A test that pins down a previously fixed defect or previously accepted behavior, so a change that brings it back fails.

**Integration / system / acceptance / end-to-end test**: Tests of interacting components / of the whole deployed system / against the customer's acceptance criteria / through the real user path from UI to storage.

## Easily confused

- **Logical vs concrete test case**: input conditions and expected behavior stated abstractly ("an amount above the limit") vs the specific values that instantiate it.
- **Branch vs condition vs MC/DC coverage**: whole-decision outcomes vs each atomic condition's values vs each condition's independent effect. Condition and decision coverage answer independent questions. With eager Boolean conjunction, the cases (true, false) and (false, true) exercise both values of both conditions while reaching only the false decision outcome. MC/DC additionally requires evidence of each condition's independent effect.
- **Mutation testing vs mutation-based fuzzing**: mutate the *program* to grade tests vs mutate *inputs* to find failures (see [03](03-fuzzing.md)).
- **Parameterized test vs property-based test**: the same test body over a hand-listed table of inputs vs over generated inputs with a general property.
- **Load vs performance test**: behavior under expected or peak volume vs measured latency or throughput against a target. A system can pass one and fail the other.
- **Seed vs reproducibility**: a seed fixes the random generator; reproducibility also requires the same code, versions, environment, and test order.

## Other terms in scope

- **Test structure:** unit test; logical test case; concrete test case; fixture; setup; teardown; assertion; test script; test suite; test harness; test-driven development (TDD)
- **Test levels:** integration test; system test; acceptance test; end-to-end test; regression test
- **Black-box design:** black-box testing; positive test; negative test; combinatorial testing; pairwise testing; requirements coverage; test obligation
- **BDD:** user story; behavior-driven development (BDD); scenario; Given–When–Then; Gherkin; Cucumber; step definition; scenario outline; data table; regular expression (step matching)
- **Structural testing:** white-box testing; structural testing; statement coverage; branch coverage; decision coverage; condition coverage; path coverage; program mutant; killed mutant; surviving mutant; JaCoCo (Java coverage tool)
- **Randomized testing:** randomized testing; parameterized test; sized generation; biased generation; checker; seed; reproducibility; state transition; junit-quickcheck
- **Web and mobile:** API; REST; HTTP verb; HTML; XML; XPath; browser automation; Selenium WebDriver; Appium; mobile lifecycle; emulator; gesture; Minimal Essential Test Strategy (METS)
- **Nonfunctional:** security test; OWASP; load test; performance test; JMeter

## Reporting notes

- Report the **oracle** for each test claim. "Ran without exceptions" is a weak oracle; say so.
- For coverage, name the criterion (statement, branch, MC/DC) and the tool, and never present coverage as fault detection. If you ran mutation analysis, give the score and how equivalent mutants were handled.
- For PBT, give the property, the generator (and what it cannot produce), the number of cases, the seed, and any discarded-input ratio. A high discard rate is a vacuity warning (AGENTS.md rule 7).
- Report skipped, xfailed, quarantined, and flaky tests explicitly. A green CI run with skipped tests is not "all tests pass".
- When you mock a dependency, the result holds only under the mock's assumed behavior. State that assumption.
- If you wrote the tests that you then report as passing, say so, and say whether you saw them fail first (e.g. on a mutant or before the fix).
