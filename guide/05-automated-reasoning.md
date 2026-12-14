# 05 · Automated reasoning and analysis

← [AGENTS.md](../AGENTS.md)

## Scope

Automated reasoning turns correctness questions into logical formulas that a solver decides. This file covers SAT and SMT solving, symbolic and concolic execution (which use solvers to find inputs that reach given paths), search-based test generation, and mining likely specifications from observed runs.

## What these methods establish, and what they don't

- A solver answer is about **the formula you gave it**. If the encoding of the program, its semantics, or its environment is wrong, the answer is about something else.
- **unsat** on a negated verification condition means the VC is valid (modulo solver soundness and encoding fidelity). **sat** returns a model: a candidate counterexample to check against the real code. **unknown** or a timeout establishes nothing.
- Symbolic exploration reasons over path constraints. Report properties checked by the solver as **solver-checked** for the explored domain and encoding. Concolic runs and replayed inputs also yield **tested** evidence where an oracle judges concrete executions.
- Mined invariants are **hypotheses**: properties that held on the observed runs. They become specifications only after a person validates them.

## Core definitions

**SAT**: The Boolean satisfiability problem: is there a **truth assignment** making a propositional formula true? NP-complete, yet modern CDCL solvers handle millions of variables.

**SMT (satisfiability modulo theories)**: Satisfiability of first-order formulas where symbols have fixed meanings in background **theories** (integers, bit-vectors, arrays, uninterpreted functions). Z3 and cvc5 are examples; SMT-LIB is the standard input language.

**Model (solver sense)**: A satisfying assignment the solver returns for a satisfiable formula. For a negated VC, it is a counterexample to the encoded condition and a candidate failure of the implementation.

**Decision procedure**: An algorithm that always terminates with a correct yes/no answer for a class of formulas, e.g. **congruence closure** for **equality with uninterpreted functions (EUF)**.

**Refutation / resolution**: Proving a formula valid by showing its negation unsatisfiable / the inference rule that combines clauses to derive the empty clause (a contradiction).

**DPLL(T)**: The architecture of modern SMT solvers. A SAT engine searches over the Boolean structure, and theory solvers check that the chosen literals are consistent in the theory.

**Theory combination (Nelson–Oppen)**: Combining decision procedures for separate theories by exchanging equalities between shared variables. It requires conditions such as **stable infiniteness**, and **convexity** makes the exchange cheaper.

**Quantifier instantiation / triggers / E-matching**: Solvers handle `∀` by instantiating it with ground terms. **Triggers** (patterns) choose which terms to use, and **E-matching** finds matching terms modulo known equalities. Bad triggers cause timeouts (too many instances) or spurious failures (too few). This is incompleteness, not a counterexample.

**Symbolic execution**: Running a program on symbolic inputs, keeping a **symbolic state** and a **path condition** (the constraints on inputs needed to take the current path). A solver checks **path feasibility** and produces concrete inputs for each feasible path.

**Concolic execution**: Concrete plus symbolic. Run on a concrete input, record the path condition, negate one branch constraint, and solve for an input that takes the other side. Concrete values let it handle operations the solver can't model.

**Path explosion**: The number of paths grows exponentially with branches and is unbounded with loops. This is why symbolic execution rarely explores everything. **Function summaries** mitigate it by reusing results per function.

**Search-based test generation**: Treating test generation as optimization over a **search space** of inputs, guided by a **fitness function** such as **branch distance** (how close an input came to flipping a target branch), using **metaheuristics** like **hill climbing** or **genetic algorithms**.

**Specification mining / dynamic invariants**: Inferring likely preconditions, postconditions, and invariants from observed executions (Daikon-style), e.g. "`x > 0` held at every call".

**Taint / information-flow tracking**: Marking data from untrusted sources and tracking where it flows at run time, to detect it reaching sensitive sinks. See [09](09-advanced-topics.md) for static information-flow security.

## Easily confused

- **sat vs valid**: "sat" means *some* assignment works. To show `P` always holds, check that `¬P` is **unsat**.
- **unsat vs unknown**: a definite answer vs the solver gave up (incomplete theory, quantifiers, timeout). Never report "unknown" as "no counterexample".
- **Symbolic vs concolic execution**: purely symbolic state vs a concrete run that also collects constraints.
- **Mined invariant vs specification**: an observation over the runs you happened to execute vs an intended requirement. A mined `x > 0` may only reflect weak test inputs.
- **Path coverage vs path feasibility**: how many paths a test suite executes vs whether a path can execute at all.

## Other terms in scope

- **Solving:** Boolean satisfiability (SAT); satisfiability modulo theories (SMT); truth assignment; satisfiable; unsatisfiable; validity; array theory; theory combination; stable infiniteness; convexity; quantifier instantiation; trigger; E-matching; SMT-LIB; Z3
- **Path-based analysis:** symbolic state; symbolic variable; path condition; constraint solving; function summary
- **Search:** search space; fitness function; branch distance; hill climbing; genetic algorithm; metaheuristic
- **Inference and flow:** specification mining; dynamic invariant; inferred precondition; inferred postcondition; taint; information-flow tracking

## Reporting notes

- Report SAT/SMT results as **solver-checked** for the encoding. For a claim about the implementation, identify the derivation or correspondence from code to formula, any bounded unrolling, and the trusted tools. For a proof, name the theorem, proof method, hypotheses, and base of trust. A hand-written mathematical argument or proof-assistant development can supply proof evidence.
- State which formula was checked (e.g. "¬(balance' ≥ 0) under the transfer encoding: unsat"), not just "Z3 said unsat".
- Show (or link) the encoding: which program, which semantics (machine integers or mathematical ones, overflow, aliasing), and which assumptions were added as axioms.
- Report the solver, version, theories or logic, timeout, and the raw result (`sat` / `unsat` / `unknown`). For `sat`, show the model and whether it reproduces as a real failure.
- For symbolic or concolic runs, report paths explored vs paths pruned, loop and depth bounds, and time budget. State results as "on explored paths".
- Present mined invariants as candidates ("held on 1,240 observed calls") and say what would confirm or refute each one.
