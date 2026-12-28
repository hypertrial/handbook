---
id: baseline-revision
term: Baseline revision
family: standards
see: [affected-check, candidate-revision]
standard: version-control#terms
---
Definition: The revision against which a change is compared when selecting affected checks or fingerprinting a working tree.

Example: `make ci` compares the working tree with baseline revision 9f3c2ab6d1e480a57c23f9b0e8d4a17c65b2e390 to choose the `schema-diff` affected check. When that commit is missing from a shallow clone, every affected check runs instead.
