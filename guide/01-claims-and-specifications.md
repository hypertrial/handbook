# 01 · Claims and specifications

← [AGENTS.md](../AGENTS.md)

## Scope

Before anything can be verified, someone has to say what "right" means. This file covers how correctness claims are scoped, how requirements become checkable contracts, and how a concrete data representation is tied to the abstract value it stands for. Every other method in this guide checks code *against* something defined here.

## What a specification establishes, and what it doesn't

- A precise spec makes a claim **checkable**. It is the "property" part of every verification claim (AGENTS.md §1).
- A spec establishes nothing by itself. Whether it captures the real need is a **validation** question.
- An under-specified or vacuous spec can be "satisfied" by wrong code. Weak specs are the most common reason a passing check means little.

## Core definitions

These are the general assurance terms. The [Hypertrial terminology standard](https://github.com/hypertrial/standards/blob/68bf77a622e01aaa9d52e3a656daf7895c0b6b0fd8040a669b8f0c003d43c8a3/standards/terminology.md) defines the data-investigation terms and relies on the definitions here for specification, property, invariant and formal verification.

**Specification**: A precise statement of the behavior an artifact must have: allowed inputs, required outputs, state changes, errors, and the environment it assumes.

**Property**: One checkable claim about behavior, e.g. "the output is sorted" or "the lock is never held twice". A spec is usually a set of properties.

**Model**: A simplified, analyzable representation of a system or its environment. Results about a model hold for the real system only to the extent the model is faithful.

**Correctness**: Agreement between an artifact and its specification. It is always *relative to a spec*; there is no spec-free "correct".

**Software assurance**: The justified confidence that software meets its requirements, built from the combined evidence and its stated limits.

**Fault, error, and failure.** A fault can cause an erroneous internal state. If the error reaches the service boundary, the observed service can depart from its specification, producing a failure. A counterexample is an input, execution, or model behavior that falsifies a stated property under the applicable oracle or semantics.

**Dependability.** The ability to provide service that users can justifiably rely on, encompassing attributes such as reliability, availability, safety, integrity, and maintainability. [Avižienis et al., 2004, §2](https://www.landwehr.org/2004-aviz-laprie-randell.pdf)

**Static vs dynamic verification**: Static methods reason about the code without running it (type checking, static analysis, proof). Dynamic methods observe executions (testing, fuzzing, runtime monitoring).

**Formal verification**: Verification by mathematical reasoning against a formal spec, covering every behavior within the theorem's scope (proof, exhaustive model checking).

**Decidability**: Whether an algorithm exists that always terminates with the correct yes/no answer. Most interesting program properties are undecidable in general (Rice's theorem). That is why every automated tool approximates, bounds its search, or needs human input.

**Precondition / postcondition**: What must hold when an operation is called (the caller's obligation) / what the operation guarantees on return if the precondition held (the callee's obligation).

**Invariant**: A property that holds at every observation point of interest: across calls for an object (class or representation invariant), at each loop head (loop invariant), or in every reachable state (system invariant).

**Assertion**: A condition stated at a program point that must hold whenever execution reaches it. It is checked at run time or proved statically.

**Frame condition / modifies clause**: What an operation is allowed to change. Everything outside the frame is guaranteed unchanged. Without one, callers can conclude nothing about the state the callee did not mention.

**Old state**: The pre-call value of an expression, referenced in a postcondition (e.g. `old(balance) - amount`).

**Design by contract**: Writing preconditions, postconditions, and invariants as part of an interface, so tests, runtime checks, and proofs all use the same claims.

**Executable specification**: A spec that can be run, e.g. a reference implementation or a property function used as a test oracle.

**Refinement**: An implementation refines a spec if every behavior it can exhibit is allowed by the spec. Refinement lets you prove properties at the abstract level and carry them down.

**Vacuity**: A property that holds only because its premise can never be true (contradictory preconditions, an unreachable assertion). A vacuously true result is not evidence. See AGENTS.md rule 7.

**Abstraction function (AF)**: Maps each valid concrete representation to the abstract value it represents, e.g. a sorted array ↦ the set of its elements.

**Representation invariant (RI)**: The condition a concrete representation must satisfy to be meaningful, e.g. "the array is sorted and has no duplicates". The AF is defined only on representations that satisfy the RI.

**Abstraction relation**: A generalization of the AF where one concrete state may correspond to several abstract values, or the other way around. Used when a function is too restrictive.

**Representation exposure**: Client code can reach and mutate the internal representation (via a returned reference or an alias), so the type can no longer guarantee its RI.

## Easily confused

- **Assertion vs assumption**: an assertion is *checked*; an assumption is *taken as given*. In a verifier, `assert` creates a proof obligation and `assume` discharges one without proof.
- **Underspecification vs nondeterminism**: the spec allows several outcomes (any is correct) vs the system itself may produce different outcomes on the same input. Tests must not encode one arbitrary choice from an underspecified spec as "the" answer.
- **Functional vs nonfunctional requirement**: what the system computes vs how well it does so (latency, memory, security, availability). Both can be specified and verified, with different methods.
- **Encapsulation vs information hiding**: language-level restriction of access vs the design principle that clients should not depend on representation choices. Encapsulation enforces hiding; it does not guarantee it.
- **Representation independence vs observational equality**: clients cannot distinguish two representations of the same abstract value vs two values are equal if no client operation can tell them apart.

## Other terms in scope

- **Failure vocabulary:** fault; error; failure; counterexample; dependability (see [core definitions](#core-definitions))
- **Logical status of tools:** soundness; completeness (see AGENTS.md §3); trusted computing base; residual risk (see [08](08-assurance-and-reporting.md))
- **Kinds of verification:** static verification; dynamic verification; formal verification; software assurance; correctness; decidability
- **Requirements:** functional requirement; nonfunctional requirement; testability; exceptional behavior; assumption; nondeterminism
- **Data abstraction:** abstract data type (ADT); abstract value; representation space; representation independence; encapsulation; information hiding; aliasing; mutability; immutability; defensive copying; observational equality; interface; subtyping

## Reporting notes

- Quote the property you checked, verbatim, before reporting a result. If you wrote the spec yourself, label it "assumed spec" so the user can validate it.
- Report environmental assumptions (input validity, single-threaded use, trusted callers) as part of the spec, not as footnotes.
- When a representation invariant exists, say whether it was checked (by an `assertRep()` call or a proof) at the end of every mutator and constructor, or only somewhere.
- If a spec allows exceptions or error returns, say whether those paths were checked too.
