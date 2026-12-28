---
id: branch-coverage
term: Branch coverage
family: assurance
see: [statement-coverage, test-adequacy]
---
Definition: The fraction of decision outcomes, such as the true and false edges of each condition, that run at least once during the test suite's executions.

Example: In a function containing only "if amount > limit:", a test that passes amount 50 with limit 100 takes the false edge alone. Branch coverage for that function is 1 of 2 outcomes, or 50 percent.
