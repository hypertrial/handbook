---
id: trusted-base
term: Trusted base
family: standards
see: [axiom, assumption]
standard: reporting#terms
---
Definition: The components whose correctness a result depends on without being checked by the result itself, such as a kernel, solver, compiler or external specification.

Example: The sorting proof is accepted by the Coq 8.19 kernel and depends on two axioms declared in its header. The kernel, the Coq toolchain and those two axioms form the trusted base for that verification claim.
