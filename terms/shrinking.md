---
id: shrinking
term: Shrinking
family: assurance
see: [property-based-testing, delta-debugging]
---
Definition: The automatic reduction of a failing test input to a smaller input that still violates the property, so the cause is easier to see.

Example: A property test fails on a 300-element list. Shrinking reduces it to the two-element list [0, -1], which still breaks the sorted-output property and points at the comparator's handling of negative numbers.
