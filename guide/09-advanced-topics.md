# 09 · Advanced topics

← [AGENTS.md](../AGENTS.md)

## Scope

This file covers four specialist areas that extend the core methods:

- **A. Verifying real languages**: C through the Verified Software Toolchain, and Rust or Go through verifier frontends (Prusti, Gobra) that encode source programs into an intermediate verifier.
- **B. Security properties**: noninterference, information-flow control, and constant-time execution, including under speculation.
- **C. Mathematical foundations**: the type-theoretic and algebraic machinery used to formalize specifications in a proof assistant.
- **D. Proof automation and verifier soundness**: tactics and metaprogramming, and proving that a verifier or VC generator is itself correct.

## What these methods establish, and what they don't

- A proof about C or Rust code holds under the **source-language semantics the tool formalizes**, plus its assumptions about compilers, external functions, and unverified libraries. VST, for example, relates to CompCert's C semantics. A frontend's **encoding** into Viper or a similar tool is part of the trusted base unless it is proved correct.
- Security proofs hold for the stated **observation model** (what an attacker can see: outputs, timing, memory addresses, cache state, speculative loads). A constant-time proof under a sequential model says nothing about speculative attacks.
- Proof automation is only as trustworthy as the kernel checking its output. A tactic that produces kernel-checked terms adds no trust; an unchecked oracle or `native_decide`-style shortcut does.

## Core definitions

### A. Real languages

**Verified Software Toolchain (VST) / Verifiable C**: A separation-logic program logic for C, proved sound in Rocq with respect to CompCert's C semantics. Proofs link C functions to **functional models** written in Rocq.

**Function / API specification**: A separation-logic pre- and postcondition per C function (VST's `funspec`). An **external-function specification** describes a function whose body isn't verified (e.g. `malloc`, OS calls) and is trusted.

**Verified Software Unit (VSU)**: A VST module packaged with its exported specs and **abstract predicate declarations**, so modules can be verified separately and joined by **module linking**.

**C integer semantics / overflow obligation**: C arithmetic is on bounded machine integers, and signed overflow is undefined behavior. Verifiers generate an obligation to prove that no overflow occurs, or model wrap-around explicitly for unsigned types.

**Source-language encoding**: How a frontend (Prusti for Rust, Gobra for Go) translates source programs and their annotations into an intermediate verifier like Viper. **Ownership types** and **mutable borrows** in Rust supply much of the permission reasoning for free.

### B. Security

**Noninterference**: Secret (high) inputs have no effect on public (low) outputs. Formally, two runs that agree on low inputs produce the same low observations. It is a **hyperproperty**: a property of pairs of runs, so it can't be tested one run at a time.

**Termination-sensitive vs termination-insensitive noninterference**: Whether the termination behavior itself counts as an observation. The sensitive version requires **equitermination**: both runs terminate, or both diverge.

**Information-flow control (IFC)**: Tracking **security labels** on data to prevent **explicit flows** (`low := high`) and **implicit flows** (branching on `high`, then writing `low`). It can be enforced statically by a **security type system** or dynamically by an **instrumented semantics** or **secure multi-execution** (running the program once per security level).

**Side channel**: Information leaked through observable behavior that isn't a program output: timing, memory access patterns, cache state, power.

**Cryptographic constant time**: Control flow and memory addresses don't depend on secrets. This is noninterference with an observation model of branches and addresses.

**Speculative constant time**: A constant-time property evaluated under a **speculative semantics** that models mispredicted execution. State the semantics and leakage model used by the check. [SPECTECTOR paper](https://spectector.github.io/papers/spectector_SP2020.pdf)

**Speculative load hardening (SLH)**: A compiler mitigation that uses a propagated predicate to harden susceptible loads. Evidence for a particular transformation depends on the specified semantics, observation model, and output artifact. [LLVM SLH design](https://llvm.org/docs/SpeculativeLoadHardening.html)

### C. Mathematical foundations

**Universe hierarchy**: Types live in a hierarchy (`Type 0 : Type 1 : …`, with `Sort` as the general form in Lean) to avoid paradoxes. **`Prop`** is the universe of propositions.

**Impredicativity / proof irrelevance**: `Prop` can quantify over all propositions, including itself / any two proofs of the same proposition are equal. Together these imply **elimination restrictions**: you generally can't extract computational data from a proof.

**Classical axioms**: **Excluded middle** and the **axiom of choice** are not in the constructive core. In Lean, `Classical.em` is derived from choice, propositional extensionality, and function extensionality. Audit the underlying dependencies with `#print axioms`. In Rocq, inspect the particular classical library and use `Print Assumptions` on the theorem. [Lean's derivation](https://lean-lang.org/theorem_proving_in_lean4/Axioms-and-Computation/#the-law-of-the-excluded-middle)

**Quotient type / setoid**: Building a type of equivalence classes under an **equivalence relation** (e.g. rationals from integer pairs) / carrying the relation alongside the type instead and proving that functions respect it. **Lifting** defines functions on the quotient from functions that respect the relation.

**Typeclass**: A mechanism for overloading and structure (e.g. `Monoid α`). Algebraic hierarchies (semigroup → monoid → group, semiring → ring → field) are built from typeclasses.

**Real-number construction**: The reals built from **Cauchy sequences** of rationals or from **Dedekind cuts**. Specs over ℝ describe ideal arithmetic. Code that uses floating point needs a separate argument relating it to the real-number model.

### D. Proof automation and verifier soundness

**Tactic combinator / proof search**: Building tactics from tactics (`first`, `repeat`, `<;>`) / automatically trying sequences of steps (`aesop`, `auto`).

**Metaprogramming**: Writing programs that manipulate proof-assistant terms and goals (in Lean, via the `MetaM` and `TacticM` monads, macros, and **elaboration**). **Metavariables** are holes in a term being constructed; goal management tracks them.

**Generator soundness / VC-generator correctness**: A proof that if all VCs a generator emits are valid, the program really satisfies its contract under the language semantics. Without it, the generator sits in the trusted base.

## Easily confused

- **Encoding bug vs program bug**: a verifier frontend can mistranslate code. A proof of the encoding is not automatically a proof of the source.
- **Secrecy vs integrity**: secrets mustn't flow to public outputs vs untrusted data mustn't flow to trusted sinks. These are duals using the same IFC machinery.
- **Explicit vs implicit flow**: a direct assignment vs a leak through control flow.
- **Sequential vs speculative constant time**: different observation models; the second is strictly stronger.
- **Quotient vs setoid**: a new type whose equality is the relation vs the original type plus a relation everyone must respect.
- **Tactic vs proof term**: the script that builds the proof vs the object the kernel checks. Only the second is evidence.

## Other terms in scope

- **C and frontends:** Verified Software Toolchain (VST); Verifiable C; function specification; API specification; functional model; C integer semantics; array; list segment; null-terminated string; malloc/free; field compatibility; Verified Software Unit (VSU); abstract predicate declaration; module linking; external-function specification; source-language encoding; overflow obligation; ownership type; mutable borrow; Gobra; Prusti
- **Security:** secrecy; noninterference; secure multi-execution; termination-sensitive noninterference; equitermination; information-flow control (IFC); security label; explicit flow; implicit flow; security type system; instrumented semantics; observable behavior; side channel; cryptographic constant time; speculative semantics; speculative constant time; speculative load hardening (SLH); transformation correctness
- **Foundations:** universe hierarchy; `Sort`; `Prop`; impredicativity; proof irrelevance; elimination restriction; axiom of choice; excluded middle; subtype; quotient type; equivalence relation; setoid; typeclass; semigroup; monoid; group; semiring; ring; field; coercion; normalization; multiset; finite set; preorder; partial order; linear order; complete lattice; rational number; quotient construction; lifting; Cauchy sequence; real-number construction; Dedekind cut
- **Automation:** tactic combinator; proof search; simplification; rewriting; congruence; arithmetic automation; reflection; metaprogramming; macro; expression representation; elaboration; metavariable; goal management; `MetaM`; `TacticM`; proof term; proof kernel; trusted computing base; axiom; extraction; generator soundness; VC-generator correctness; proof certificate

## Reporting notes

- For C or Rust/Go verification, name the toolchain, the source semantics it assumes, every external-function spec relied on, and whether overflow and undefined behavior were checked.
- For security claims, state the property (noninterference, constant time, …), the observation model, and the attacker model. "Constant time" without an observation model is incomplete.
- For formalized math, report classical axioms used and how numerical code (floats, fixed point) relates to the real-number model, or that it doesn't.
- For custom tactics or automation, confirm the kernel checks their output. Report any use of unchecked evaluation or external oracles as trusted.

## Primary sources and scope

- [Verifiable C](https://vst.cs.princeton.edu/veric/) describes the program logic and its soundness with respect to CompCert C semantics. Individual C proofs still depend on their specifications and external-function assumptions.
- [Prusti](https://www.pm.inf.ethz.ch/research/prusti.html), the [Gobra tutorial](https://github.com/viperproject/gobra/blob/master/docs/tutorial.md), and the [Viper tutorial](https://viper.ethz.ch/tutorial/) describe their Rust and Go frontends, intermediate language, and verification infrastructure. Their coverage and trusted encodings depend on the tool and version.
- [Almeida et al., 2016](https://www.usenix.org/conference/usenixsecurity16/technical-sessions/presentation/almeida) describe a two-execution reduction for constant-time verification and its implementation for optimized LLVM code. The paper's model and assumptions determine the reach of each result.
- [SPECTECTOR](https://spectector.github.io/papers/spectector_SP2020.pdf) formalizes speculative noninterference under its speculative semantics. [LLVM's SLH design](https://llvm.org/docs/SpeculativeLoadHardening.html) describes an implementation strategy and its limitations.
