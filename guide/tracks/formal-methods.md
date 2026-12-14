# Formal methods and concurrency

[Handbook index](../index.md) · [Assurance cases](../core/assurance-cases.md)

Formal methods describe behavior and check properties against a mathematical representation. Use them when a precise invariant, protocol, or concurrency property warrants explicit assumptions and tool effort.

## Workflow

1. State the property, the artifact and version, and the environment. Separate termination, functional correctness, race freedom, deadlock freedom, and progress.
2. Select a representation and method. Contracts and deductive proof suit component behavior. Temporal logic and model checking suit evolving state and interactions. Identify finite bounds and fairness assumptions.
3. Map model states and events to implementation observations. Record omissions, initialization, scheduler and memory-model assumptions, and whether conformance is argued, tested, or proved.
4. Check the property, premises, reachability and known-bad controls. Record raw tool result, version, bounds, trusted components, axioms, unfinished obligations and counterexamples.
5. Trace the conclusion and remaining obligations into the [assurance case](../core/assurance-cases.md). Recheck on changes to code, model, dependencies or configuration.

For linearizability, record invocation and completion events with operation results, then check whether each history admits a legal sequential order respecting real-time order. A finite history check covers only those recorded histories. Weak-memory behavior and implementation-level scheduling need explicit treatment. See [deductive verification](../06-deductive-verification.md) and [model checking](../07-temporal-concurrent-certified.md).

## Hypothetical example

A team models a two-worker queue at a specified model revision. Each enqueued item has a unique identity, even when two payloads are equal. The claim is that no item identity is removed twice. A bounded model check through depth 12 finds no violation for capacity two. The decision is to accept this as evidence for those model traces and continue implementation conformance testing. The model assumes atomic enqueue and dequeue and a sequentially consistent memory model. It omits crashes and queue persistence. A deliberately broken transition that removes the same item identity twice should yield a counterexample before relying on the check. This is an illustration, with no run claimed.

## References

- [Software Foundations, Hoare Logic](https://softwarefoundations.cis.upenn.edu/plf-current/Hoare.html)
- [CMU 15-414, linear temporal logic](https://www.cs.cmu.edu/~15414/lectures/18-ltl.pdf)

## Executable case

The [concurrent FIFO history case](../../examples/formal-concurrency/README.md) checks completed bounded histories and includes a weak-memory lab. Its report distinguishes the tuple oracle, recorded implementation behavior, and the separate memory model.

The [FIFO proof and trace comparison](../../examples/queue-fifo-proof/README.md) machine-checks a sequential model theorem and compares a Python queue with that model on 121 fixed traces. Its report lists the axiom audit and the separate comparison bounds.
