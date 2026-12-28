---
id: axiom
term: Axiom
family: assurance
see: [trusted-base, admitted-goal]
---
Definition: A formula accepted without proof in a formal system, which every derivation in that system may use as a premise.

Example: Running #print axioms on a Lean theorem lists the axioms it uses, such as propext, Quot.sound and Classical.choice. A reader can then see which axioms the result depends on.
