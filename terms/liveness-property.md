---
id: liveness-property
term: Liveness property
family: assurance
see: [safety-property, fairness-assumption]
---
Definition: A property asserting that some good thing eventually occurs, so no finite execution prefix alone can violate it.

Example: "Every submitted job eventually reaches the state done" is a liveness property. A job still waiting after 10 hours has not yet violated it, because a violation requires an infinite run in which the job never finishes.
