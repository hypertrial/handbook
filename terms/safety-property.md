---
id: safety-property
term: Safety property
family: assurance
see: [liveness-property, invariant]
---
Definition: A property asserting that some bad thing never occurs, so every violation is witnessed by a finite execution prefix.

Example: "The account balance never goes negative" is a safety property. A violating run is a finite trace ending in the withdrawal that drives the balance to -5, which a checker can report as a counterexample.
