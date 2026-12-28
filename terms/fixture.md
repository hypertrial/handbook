---
id: fixture
term: Fixture
family: assurance
see: [test-double, flaky-test]
---
Definition: A fixed, prepared state or input, such as data, files or service instances, that a test sets up before it runs and tears down afterward.

Example: A pytest fixture creates a temporary SQLite file holding three customer rows, yields its path to each test that uses it, and deletes the file afterward. Each such test starts from the same three rows.
