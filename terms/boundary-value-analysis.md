---
id: boundary-value-analysis
term: Boundary-value analysis
family: assurance
see: [equivalence-partition, fault]
---
Definition: A test design method that selects inputs at and just beside the edges of each equivalence partition, where off-by-one faults tend to occur.

Example: For the rule "18 to 64 gets 10 percent", the boundary tests are ages 17, 18, 64 and 65. A check written as age < 64 instead of age <= 64 fails at 64, while the midpoint 40 still passes.
