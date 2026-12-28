---
id: vacuity
term: Vacuity
family: standards
see: [known-bad-control, precondition]
standard: reporting#terms
---
Definition: The condition in which a property holds only because its premises can never be satisfied or its relevant behavior is never reached.

Example: The property that every order with a negative quantity is rejected passes trivially if the generator never emits a negative quantity. The report shows a witness count of zero for that premise, so the pass is vacuous.
