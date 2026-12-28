---
id: bounded-model-checking
term: Bounded model checking
family: assurance
see: [model-checking, sat]
---
Definition: A model-checking method that encodes all executions up to a fixed depth k as a satisfiability problem, checking a property only within that bound.

Example: A bounded checker run at depth 10 on a queue that can receive 20 messages reports no violation. The claim covers executions of at most 10 steps, so executions of 11 or more steps are unexamined.
