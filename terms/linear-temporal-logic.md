---
id: linear-temporal-logic
term: Linear temporal logic
family: assurance
see: [safety-property, liveness-property]
---
Definition: A logic for properties of infinite executions, built from operators such as always, eventually, next and until over a linear sequence of states.

Example: The formula G (request implies F grant) states that every request is eventually followed by a grant. An infinite run with a request at step 3 and no later grant violates it; no finite prefix of that run does.
