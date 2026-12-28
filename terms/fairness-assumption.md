---
id: fairness-assumption
term: Fairness assumption
family: assurance
see: [liveness-property, counterexample]
---
Definition: A constraint on allowed executions, such as weak fairness, that excludes schedules in which an action stays continuously enabled yet is never taken.

Example: Without weak fairness, a scheduler that always picks process A makes "B eventually runs" false, and a checker reports that schedule as a counterexample. Assuming weak fairness of B's step rules out that schedule, so the claim holds under the stated assumption.
