---
id: metamorphic-testing
term: Metamorphic testing
family: assurance
see: [differential-testing, oracle]
---
Definition: A testing method that checks a relation between the outputs of related inputs, such as an input and its transformed version, when no exact expected output is known.

Example: A search ranking function should return the same results when query terms are reordered. The test runs "red shoes" and "shoes red" and asserts identical result lists, with no expected ranking needed.
