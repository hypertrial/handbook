---
id: fault
term: Fault
family: assurance
see: [error, failure]
---
Definition: A defect in an artifact, such as a line of code or a configuration setting, that may produce an error when the defective part executes.

Example: A revenue job computes sum(orders[:n + 1]) where sum(orders[:n]) was intended. The line is a fault that stays latent until the extra order has a nonzero amount.
