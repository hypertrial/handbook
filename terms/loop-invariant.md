---
id: loop-invariant
term: Loop invariant
family: assurance
see: [verification-condition, invariant]
---
Definition: A property that holds before every iteration of a loop, is preserved by each iteration, and together with the exit condition implies the loop's postcondition.

Example: For "s = 0; i = 0; while i < n: s += a[i]; i += 1", the invariant is 0 <= i <= n and s equals the sum of a[0..i-1]. At exit i = n, so s is the sum of all n elements.
