---
id: proof-assistant
term: Proof assistant
family: assurance
see: [proof-certificate, trusted-base]
---
Definition: An interactive software tool in which users state theorems and build proofs that a small trusted kernel checks mechanically, such as Coq, Lean or Isabelle.

Example: A Lean theorem that addition on natural numbers commutes, proved by applying Nat.add_comm, is accepted only if the kernel type-checks the proof term. Trust then rests on the kernel and on any axioms the proof uses.
