---
id: unit-test
term: Unit test
family: assurance
see: [integration-test, test-double]
---
Definition: A test that exercises one function, class or module in isolation, with its collaborators replaced by test doubles, and checks its output.

Example: A test calls apply_discount(100.0, 0.15) and asserts the result is 85.0. It touches no database or network, because the function takes plain numbers and returns one.
