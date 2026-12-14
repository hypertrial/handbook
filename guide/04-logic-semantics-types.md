# 04 · Logic, semantics, and types

← [AGENTS.md](../AGENTS.md)

## Scope

This file covers the foundations that every proof rests on. It includes the logic used to state and prove claims, proof assistants that check those proofs mechanically, formal semantics that say what a program *means*, and type systems and static analyses that rule out classes of errors before execution.

## What these methods establish, and what they don't

- **proved (machine-checked)**: a proof assistant's kernel accepted a proof of the stated theorem. The trust lies in the kernel, any axioms used, and the theorem statement matching the intent.
- **type-checked**: the guarantee of a *sound* type system holds (well-typed programs don't get stuck). It says nothing about properties the types don't express.
- **statically analyzed**: the analysis's abstraction yielded these facts. Sound analyses overapproximate and may report false positives. Practical bug finders are often unsound and miss bugs. Say which kind it is.
- Every proof about a program is a proof about **its semantics as formalized**. If the formal semantics differs from the real compiler or runtime, the proof doesn't transfer.

## Core definitions

**Entailment (⊨) vs derivability (⊢)**: A formula is entailed if it is true in every model where the premises are true. It is derivable if a proof exists in the proof system. A logic is **sound** if ⊢ implies ⊨ and **complete** if ⊨ implies ⊢.

**Satisfiable / valid**: True in some model / true in every model. A formula is valid iff its negation is unsatisfiable.

**Constructive vs classical logic**: Constructive logic requires a proof of `∃x. P x` to exhibit an `x`, and does not assume excluded middle (`P ∨ ¬P`). Classical logic does. Rocq's core and Lean's `Prop` are constructive unless classical axioms are imported.

**Structural induction**: Proving a property for every value of an inductive type by proving it for each constructor, assuming it for the constructor's recursive arguments (the **induction hypothesis**). Choosing the right hypothesis, often by generalizing the goal first, is the main skill.

**Induction on evidence**: Induction over the derivation of an inductively defined relation (e.g. "`n` is even"), not over a data value.

**Proof assistant**: A system (Lean 4, Rocq/Coq, Isabelle) in which definitions, theorems, and proofs are written and every proof is checked by a small **kernel**.

**Tactic**: A command that transforms a proof goal (`intro`, `induction`, `rewrite`, `simp`). Tactic scripts build a **proof term**, and the kernel checks that term.

**Curry–Howard correspondence (propositions as types)**: Propositions correspond to types and proofs to programs inhabiting them. Proof checking is then type checking.

**Dependent type**: A type that depends on a value (e.g. `Vector α n`). It lets specifications live in types.

**Axiom / admitted goal**: An unproved assumption added to the context / a proof explicitly left incomplete (`sorry` in Lean, `Admitted` in Rocq). Either one makes the result conditional, and both must be reported (AGENTS.md rule 5).

**Termination checking**: A proof assistant accepts recursive definitions only if it can see they terminate (e.g. **structural recursion** on a smaller argument). This keeps the logic consistent.

**Operational semantics**: Defines program meaning by rules describing how a **configuration** (program plus state, i.e. environment and store) evolves. **Small-step** semantics gives individual reduction steps. **Big-step** semantics relates a program directly to its final result.

**Stuck state**: A non-final configuration with no applicable rule. It is the formal counterpart of a run-time error.

**Divergence**: Execution that never terminates. Big-step semantics typically cannot distinguish divergence from being stuck; small-step semantics can.

**Behavioral equivalence**: Two programs are equivalent if they produce the same results from every starting state. A **congruence** lets equivalent parts be swapped inside any context. Compiler optimizations (e.g. **constant folding**) must be **semantics-preserving transformations**.

**Type soundness**: Well-typed programs don't go wrong. It is usually proved as **progress** (a well-typed term is a value or can step) plus **preservation** (stepping keeps the type).

**Subtyping / subsumption**: `S <: T` means a value of `S` can be used where `T` is expected. The subsumption rule lets the type checker apply this.

**Dataflow analysis**: A static analysis that propagates facts (live variables, possible values, nullness) along a **control-flow graph** through **transfer functions** until it reaches a **fixed point**.

**Abstract interpretation**: The general theory of sound static analysis. It executes programs over an **abstract domain** (a **lattice** of approximations such as intervals) that **overapproximates** concrete behaviors, and uses **widening** to force termination on loops.

**Monad**: A structure (`pure`, `bind`) that sequences computations with effects (failure, state, nondeterminism) in a pure language. It satisfies the **monad laws** (left identity, right identity, associativity).

## Easily confused

- **Small-step vs big-step semantics**: individual reduction steps vs whole-execution judgments. Small-step can talk about divergence and interleaving.
- **Forward vs backward proof**: reasoning from hypotheses toward the goal vs transforming the goal toward known facts (most tactic proofs are backward).
- **Typing context vs environment vs store**: assumed types of variables (static) vs values bound to names vs mutable memory contents (dynamic).
- **False positive vs false negative (analysis)**: a reported issue that can't actually occur vs a real issue the analysis missed. Sound analyses have no false negatives *for their property class*.
- **Determinism vs nondeterminism (semantics)**: every configuration has at most one successor vs several are possible. Program equivalence and correctness must quantify over all of them.
- **Denotational vs operational semantics**: meaning as a mathematical object, compositional, often via **least fixed points** on a **complete lattice**, vs meaning as execution steps.

## Other terms in scope

- **Logic:** proposition; predicate; conjunction; disjunction; implication; negation; equivalence; universal quantifier; existential quantifier; free variable; bound variable; substitution; entailment; satisfiability; validity; case analysis; mathematical induction; inductive relation; sequent calculus; soundness; completeness
- **Proof assistants and functional programming:** Lean 4; Rocq/Coq; lambda calculus; inductive type; constructor; pattern matching; polymorphism; higher-order function; map; filter; fold; proof context; rewriting; simplification; inversion; forward proof; backward proof; proof term; proof kernel
- **Effects:** pure; bind; monad laws; do notation; option monad; state monad; exceptions; nondeterminism
- **Semantics:** syntax; abstract syntax; evaluation judgment; inference rule; environment; store; configuration; state transition; multistep reduction; normal form; determinism; substitution; step-indexed evaluator; denotational semantics; compositionality; relational denotation; monotone function; complete lattice; least fixed point
- **Types and analysis:** static checking; type system; typing judgment; typing context; simply typed lambda calculus; substitution lemma; canonical forms; mutable reference; control-flow graph; transfer function; fixed point; analyzability; false positive; false negative; Infer (static analyzer); abstract domain; lattice; overapproximation; widening

## Reporting notes

- For a machine-checked proof, report the proof assistant and version, the exact theorem statement, and the output of an axiom audit (`#print axioms` in Lean, `Print Assumptions` in Rocq). Any `sorry`/`Admitted` means "not proved".
- Quote the theorem statement and check that it says what the user means. A proof that `sort` returns a sorted list, with no permutation clause, is satisfied by `fun _ => []`.
- For type-system claims, say which type system and whether its soundness is proved, assumed, or known to have holes (unchecked casts, `unsafe`, `any`).
- For static analysis, name the tool, the checked property classes, whether it is sound for them, and how findings were triaged (true positive / false positive / unknown).
