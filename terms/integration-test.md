---
id: integration-test
term: Integration test
family: assurance
see: [unit-test, end-to-end-test]
---
Definition: A test that exercises several components together through their real interfaces, such as a service and its database, to find faults at their boundaries.

Example: A test writes an order through the repository into a real Postgres container, then reads the total through the reporting query and asserts 40.00. It catches a numeric-to-text column mismatch that mocked repositories hide.
