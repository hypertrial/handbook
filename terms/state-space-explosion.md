---
id: state-space-explosion
term: State-space explosion
family: assurance
see: [model-checking, bounded-model-checking]
---
Definition: The exponential growth in reachable states as a system's components or variables increase, which makes exhaustive model checking infeasible.

Example: Ten processes with five local states each give 5^10, about 9.8 million global states, before message queues are counted. Adding one process multiplies the count by 5, which can exhaust memory for the same checker.
