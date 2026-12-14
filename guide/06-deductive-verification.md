# 06 · Deductive program verification

← [AGENTS.md](../AGENTS.md)

## Scope

Deductive verification proves that code satisfies a contract for **all** inputs. It does so by attaching assertions to the program, generating logical obligations, and discharging them with a solver or by interactive proof. This file covers Hoare logic and dynamic logic, loop invariants and termination, verification-condition generation in modular "auto-active" verifiers (Dafny, Why3, Viper, Boogie-style tools), and separation logic and permissions for heap-manipulating code.

## What deductive verification establishes, and what it doesn't

- **proved**: under the stated contracts, the semantics the verifier encodes, and the trusted solver, every execution satisfies the postcondition (partial correctness) and, if termination was proved, terminates (total correctness).
- Modular verification proves each procedure **against the contracts of its callees**. Those contracts are assumptions until each callee is itself verified.
- Every `assume`, trusted or external specification, axiom, and unverified library is an unchecked hole. Report it.
- Passing verification with a weak postcondition proves a weak property. Check the contract says what's intended.

## Core definitions

**Hoare triple `{P} c {Q}`**: If `c` starts in a state satisfying `P` and terminates, it ends in a state satisfying `Q` (partial correctness). Under total-correctness reading, `c` also must terminate. Hoare logic gives one rule per construct: assignment, sequence, conditional, while, and **consequence** (strengthen `P`, weaken `Q`).

**Partial vs total correctness**: Correct *if* it terminates vs terminates *and* is correct. Total = partial + termination.

**Loop invariant**: A predicate that holds before the loop (**initialization**), is preserved by every iteration (**preservation**), and together with the negated loop guard implies the postcondition (**exit condition**). Finding it is the main creative step. Check initialization, preservation, and the exit implication independently. For example, `x == 0` initializes after `x = 0` but fails preservation in a loop that increments `x`. A candidate can be inductive and still be too weak to imply the postcondition.

**Variant / ranking function**: An expression that maps states into a **well-founded** order (e.g. naturals) and strictly decreases each iteration or recursive call. It proves **termination**.

**Dynamic logic**: A modal logic over programs. **`[α]P`** (box) means every terminating run of `α` ends in `P`. **`⟨α⟩P`** (diamond) means some run of `α` terminates in `P`. With **nondeterministic choice** and **repetition**, the difference between box and diamond is the difference between "all runs" and "some run". Proving diamond properties of loops needs a **convergence** argument (a variant).

**Verification condition (VC)**: A logical formula whose validity implies the program satisfies its contract. A **VC generator** produces it from annotated code, and a solver or proof discharges it.

**Weakest precondition `wp(c, Q)`**: The weakest condition on the initial state guaranteeing that `c` terminates in a state satisfying `Q`. The **weakest liberal precondition** `wlp` drops the termination requirement (partial correctness). Computed by **backward reasoning** from the postcondition.

**Strongest postcondition `sp(P, c)`**: The strongest condition guaranteed after running `c` from a state satisfying `P`. Computed by **forward reasoning**.

**assert / assume / havoc**: The core verification statements. `assert e` adds a proof obligation. `assume e` adds an unproved fact; if `e` is false the path is silently ignored. `havoc x` sets `x` to an arbitrary value, which models unknown effects such as loop iterations or calls.

**Modular verification / procedure contract**: Each procedure is verified once against its own pre- and postconditions and **frame** (modifies clause). Call sites use only the callee's contract, not its body. This scales, but it makes contracts load-bearing.

**Ghost code**: Variables, fields, and statements that exist only for verification (e.g. a ghost sequence mirroring a linked list). They are erased before execution and must not influence real behavior.

**Intermediate verification language (IVL)**: A small language (Boogie, WhyML, Viper) that frontends translate into and VC generators consume. Bugs in the translation are part of the trusted base.

**Separation logic**: A logic for heap-manipulating programs in which assertions describe disjoint regions of memory. **`x ↦ v`** (points-to) says `x` holds `v` and is owned here. **`P ∗ Q`** (separating conjunction) says `P` and `Q` hold on *disjoint* heap parts.

**Frame rule**: From `{P} c {Q}`, infer `{P ∗ R} c {Q ∗ R}` when `c` doesn't touch `R`'s memory. This allows **local reasoning**: prove an operation on its **footprint** only.

**Representation predicate**: A (usually **recursive**) predicate tying heap structure to an abstract value, e.g. `list(p, [1,2,3])`. Proofs **unfold** it to access fields and **fold** it back to restore it.

**Magic wand `P −∗ Q`**: "If you add a disjoint `P`, you get `Q`." It describes a structure with a hole, as in partial traversals. The **ramified frame rule** uses it to frame around overlapping structures.

**Permissions**: The right to access a heap location. A **write** permission is full (1). **Fractional permissions** (0 < q < 1) allow reading only and can be **split** among threads and recombined. **Quantified permissions** cover unboundedly many locations (e.g. array cells).

**Self-framing assertion**: An assertion that holds permission for every location it reads, so its truth can't be changed by code that holds no permission there. Viper-style verifiers require it.

## Easily confused

- **wp vs wlp**: guarantees termination vs doesn't. `wlp` is for partial correctness and `wp` for total.
- **Precondition vs `assume`**: checked at every call site vs never checked. An `assume` inside a body is a hole; a precondition is a contract.
- **Loop invariant vs representation invariant vs system invariant**: holds at each loop head vs holds for an object between operations vs holds in every reachable state.
- **`∧` vs `∗`**: both hold on the same heap (possible aliasing) vs hold on disjoint heap parts (no aliasing).
- **Affine vs linear separation logic**: resources may be silently dropped (memory leaks go undetected) vs every resource must be accounted for.
- **Box vs diamond**: all runs (safety-like, partial correctness) vs some run (existence of a good terminating run). For nondeterministic programs, "a terminating run exists" ≠ "every run terminates".

## Other terms in scope

- **Hoare logic:** assertion; assignment rule; sequence rule; consequence rule; conditional rule; while rule; initialization; preservation; exit condition; well-founded relation; termination; box modality; diamond modality; nondeterministic choice; nondeterministic repetition; convergence
- **VC generation:** VC generation; predicate transformer; backward reasoning; forward reasoning; assert; assume; havoc; procedure contract; frame condition; modifies clause; old-state expression; ghost variable; ghost field; Why3; WhyML; Viper
- **Heap reasoning:** heap; pointer; aliasing; allocation; deallocation; heap predicate; points-to assertion; heap entailment; footprint; recursive predicate; fold; unfold; ramified frame rule; affine separation logic; read permission; write permission; permission splitting; quantified permission; heap-dependent function

## Reporting notes

- Report the verifier and version, and say whether you proved partial or total correctness (were `decreases` clauses checked?).
- List every `assume`, `{:axiom}`, `{:verify false}`, external or trusted specification, and unverified callee. A verifier's "0 errors" is conditional on all of them.
- Quote the final contract (requires / ensures / modifies) next to the result. If you weakened a postcondition or strengthened a precondition to make verification pass, say so first, with the before and after.
- Distinguish "verification failed" (possible bug, or the invariant is too weak) from "verification timed out" (solver incompleteness). Neither is a counterexample until reproduced.
- State the memory model and integer semantics used (unbounded math integers vs machine words, overflow checked or not).
