---
id: end-to-end-test
term: End-to-end test
family: assurance
see: [integration-test, acceptance-test]
---
Definition: A test that drives a complete user-facing workflow through the deployed system, from its external entry point to its observable output.

Example: A browser test logs in as a seeded user, adds two items to a cart, pays with a sandbox card and asserts the confirmation page shows a total of 58.00. No internal call is stubbed.
