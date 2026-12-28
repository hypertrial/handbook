---
id: mutation-testing
term: Mutation testing
family: assurance
see: [mutation-score, test-adequacy]
---
Definition: A method that creates small deliberately faulty variants of a program, called mutants, and checks whether the test suite detects each one.

Example: A mutant changes "balance >= amount" to "balance > amount" in a withdrawal check. If some test fails on the mutant, the suite kills it; if every test still passes, the mutant survives.
