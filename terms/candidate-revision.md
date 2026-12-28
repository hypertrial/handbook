---
id: candidate-revision
term: Candidate revision
family: standards
see: [baseline-revision, release-candidate]
standard: version-control#terms
---
Definition: The full commit identifier of the revision that gates, claims and decisions are evaluated against.

Example: The verification claims, the `make ci` run and the release decision for v1.2.0 all name candidate revision 4b7e1d0c9a2f58e6b3d1a04c7f9e2d8a51c36b07. A commit pushed afterward is a new candidate revision and needs its own verification claims and evidence records.
