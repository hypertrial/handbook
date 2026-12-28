---
id: runtime-assertion
term: Runtime assertion
family: assurance
see: [assertion, runtime-monitor]
---
Definition: A condition checked while the program runs, which halts or reports the execution when the condition is false.

Example: After writing a batch, a loader runs `if rows_out != rows_in: raise LoadError(...)`, which halts the job before consumers read the partial table. The check covers only the inputs the deployed job actually receives.
