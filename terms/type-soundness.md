---
id: type-soundness
term: Type soundness
family: assurance
see: [static-analysis, trusted-base]
---
Definition: The property of a type system that a well-typed program cannot reach a runtime state where an operation is applied to a value of an incompatible type.

Example: A compiler rejects a call of an int -> int function on the string "42". Type soundness says no run of a well-typed program reaches that call, assuming the compiler and runtime are correct.
