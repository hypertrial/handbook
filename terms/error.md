---
id: error
term: Error
family: assurance
see: [fault, failure]
---
Definition: An incorrect internal state of a running program, produced when a fault executes and not yet visible at the program's outputs.

Example: On a day when order n+1 is for 1 dollar, the internal total becomes 41 instead of 40. No caller has received that value, so the state is an error and not yet a failure.
