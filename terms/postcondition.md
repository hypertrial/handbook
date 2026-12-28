---
id: postcondition
term: Postcondition
family: assurance
see: [precondition, hoare-triple]
---
Definition: A condition an operation guarantees on exit, provided its precondition held on entry.

Example: For ys = sort(xs), the postcondition is that ys is non-decreasing and contains the elements of xs with the same multiplicities. A caller may rely on both facts after sort returns.
