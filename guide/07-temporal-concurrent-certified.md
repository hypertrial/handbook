# 07 · Temporal logic, concurrency, and certified results

← [AGENTS.md](../AGENTS.md)

## Scope

This file covers three topics about systems that evolve over time, run in parallel, or need strong guarantees about core algorithms:

- **Temporal logic and model checking**: specifying how behavior unfolds over time and exhaustively exploring a model's reachable states.
- **Concurrency**: failures caused by interleavings, and the disciplines (locks, ownership, permissions) used to prevent and prove their absence.
- **Verified algorithms and certificates**: proving data structures correct against abstract models, or having algorithms emit evidence that a small trusted checker validates.

## What these methods establish, and what they don't

- **model-checked**: every reachable behavior *of the model* satisfies the temporal property. Whether the model matches the code is a separate claim. Abstraction choices, such as bounded queues or a fixed number of processes, are part of the bounds.
- **bounded model-checked**: no violation within k steps (or within the stated unrolling). Deeper bugs may remain.
- A counterexample is a trace of the checked model under its semantics. An implementation defect claim requires justified correspondence between the trace and the implementation. Reproduce the scenario on the implementation where feasible.
- Concurrency tests that pass establish little: the scheduler explored only some interleavings. Stress testing and schedule fuzzing raise confidence but don't prove race freedom.
- A **certificate** checked by a verified checker establishes that *this output* is correct, without proving the algorithm that produced it.

## Core definitions

**Transition system / Kripke structure**: States, **initial states**, a transition relation, and (for Kripke structures) a labeling of each state with the **atomic propositions** true in it. It is the standard model for model checking.

**Trace**: An infinite (or finite) sequence of states produced by following transitions from an initial state.

**Safety property**: "Something bad never happens." It is violated by a finite prefix (e.g. two processes in the critical section at once). Invariants are safety properties.

**Liveness property**: "Something good eventually happens." It can only be violated by an infinite run (e.g. a request never answered). Proving it often requires **fairness** assumptions.

**LTL (linear temporal logic)**: Properties of individual traces using **X** (next), **G** (always), **F** (eventually), and **U** (until), e.g. `G(request → F response)`.

**CTL (computation tree logic)**: Branching-time logic in which each temporal operator is paired with a **path quantifier**: **A** (all paths) or **E** (some path), e.g. `AG EF reset` ("from every reachable state, a reset is possible").

**Büchi automaton / automata-theoretic model checking**: LTL model checking translates the *negated* property into a Büchi automaton (which accepts infinite words that visit an accepting state infinitely often), builds the **product** with the system, and checks it for **emptiness**. An accepting cycle, found via **strongly connected components**, is a counterexample.

**Bounded model checking (BMC)**: Unroll the transition relation k steps and ask a SAT/SMT solver for a violation within k. It is complete only up to k unless combined with induction (k-induction) or a completeness threshold.

**State-space explosion**: The number of states grows exponentially with variables and processes. This drives abstraction, symmetry reduction, partial-order reduction, and symbolic representations.

**Interleaving**: One possible ordering of the steps of concurrent threads. Correctness must hold over **every** interleaving the memory model allows.

**Race condition**: Behavior depends on the relative timing of events. **Data race**: two threads access the same memory location concurrently, at least one writes, and no synchronization orders them. Data races are undefined behavior in C, C++, and Rust. Safe Rust prevents data races under its soundness assumptions. Unsafe code and foreign interfaces can violate those assumptions. [Rust Reference](https://doc.rust-lang.org/stable/reference/behavior-considered-undefined.html) · [Rustonomicon](https://doc.rust-lang.org/nomicon/races.html)

**Atomicity / critical section / mutual exclusion**: An operation appears to happen all at once / a code region that must not run in two threads at once / the guarantee that it doesn't (via a **mutex** or **lock**, with **acquire** and **release**).

**Deadlock**: A set of threads each waiting for a resource another one holds, so none can proceed. Freedom from deadlock is a separate claim from race freedom.

**Thread-modular verification**: Verifying each thread separately against assumptions about what other threads may do (rely/guarantee), rather than over all interleavings.

**Lock invariant / permission transfer**: A property of the shared data that holds whenever the lock is free. Acquiring the lock transfers ownership of the data (and the invariant) to the thread, and releasing it requires re-establishing the invariant and gives ownership back. Combined with separation logic ([06](06-deductive-verification.md)), this proves race freedom.

**Functional correctness (of a data structure)**: The implementation behaves like its abstract model under the **abstraction relation**, e.g. a red-black tree implements a finite map. **Sortedness + permutation** is the full correctness spec of sorting; either alone is too weak.

**Model-based vs algebraic specification**: Specify operations by their effect on an abstract mathematical model (a map, a multiset) vs by equations relating operations (`lookup k (insert k v m) = Some v`).

**Code extraction**: Generating executable code (OCaml, Haskell, C) from a verified definition in a proof assistant. The extraction mechanism, target compiler, and runtime join the trusted base: the **compilation boundary**.

**Reflection (proof by reflection)**: Proving a goal by running a verified decision procedure inside the proof assistant on a representation of the goal, and trusting the kernel's evaluation.

**Proof certificate / verified checker**: An algorithm outputs evidence along with its answer (a permutation witness for sorting, an unsatisfiability proof from a SAT solver, a coloring for a graph). A small, independently verified checker validates the evidence, so the big algorithm needn't be trusted (**solver correctness** is replaced by checker correctness).

## Easily confused

- **Safety vs liveness**: finite vs infinite counterexamples. Different proof techniques: invariants vs variants plus fairness.
- **LTL vs CTL**: properties of every trace vs properties of the tree of possible futures. Neither subsumes the other.
- **Data race vs race condition**: a memory-level definition vs a logic-level one. Code can have either without the other.
- **Race freedom vs deadlock freedom vs functional correctness vs progress**: four separate claims. Locking everything can give race freedom and deadlock.
- **Shared memory vs message passing**: threads communicate by reading and writing common state vs by sending values over channels. Message passing avoids data races but not ordering bugs.
- **Verified algorithm vs certified output**: proved correct for all inputs vs each output checked individually.

## Other terms in scope

- **Model checking:** transition system; Kripke structure; initial state; atomic proposition; reachability; next; always; eventually; until; path quantifier; branching time; product automaton; accepting cycle; emptiness checking; strongly connected component; model checking
- **Concurrency:** process; thread; worker; shared memory; message passing; atomicity; mutex; lock; acquire/release; promise; callback; asynchronous execution; thread interference; fork/join; producer–consumer
- **Verified data structures:** sortedness; permutation; multiset; bag; ordering relation; map; binary search tree; red-black tree; trie; priority queue; binomial queue; graph coloring; model-based specification; algebraic specification; module interface; refinement; decidability; code extraction

## Reporting notes

- For model checking, report the tool, the model (and its relationship to the code: hand-written, extracted, or checked by refinement), the abstraction choices (number of processes, buffer sizes, data domains), the property in LTL/CTL, fairness assumptions, and states explored. Say "bounded to depth k" if applicable.
- For concurrency, state which claim you checked (race freedom, deadlock freedom, atomicity, linearizability, progress) and the method (sanitizer runs, stress tests, model checking, proof). "ThreadSanitizer found no races in 200 runs" is not race freedom.
- For verified data structures, give the abstract model and the abstraction relation, and say whether the extracted or compiled code is covered or only the definition in the proof assistant.
- For certificates, say what was checked (this output) and what wasn't (the generating algorithm), and whether the checker itself is verified.
