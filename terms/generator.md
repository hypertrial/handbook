---
id: generator
term: Generator
family: assurance
see: [property-based-testing, shrinking]
---
Definition: A component that produces test inputs from a defined input space, usually at random, for a property or harness to check.

Example: A generator for order records draws quantities from 1 to 50 and prices in cents from 0 to 99,999, and never produces an empty order list. That exclusion is a generator limit that the report must state.
