---
id: admitted-goal
term: Admitted goal
family: assurance
see: [axiom, trusted-base]
---
Definition: A proof obligation accepted without a checked proof, usually marked by a keyword such as Admitted in Coq, so results using it are unverified.

Example: A Coq file ends the lemma sorted_insert with Admitted. Coq accepts the file with a warning, so the report must list sorted_insert as an unproved assumption, not as a verified lemma.
