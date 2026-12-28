---
id: verification-claim
term: Verification claim
family: standards
see: [property, material-claim, evidence-kind]
standard: claims-and-evidence#terms
---
Definition: A statement that names a property, artifact and revision, evidence method, assumptions and bounds, with its outcome recorded separately.

Example: Verification claim VC-7 states that `reconcile` in `pipeline/reconcile.py` at commit 4b7e1d0c9a2f58e6b3d1a04c7f9e2d8a51c36b07 preserves the row count. Its evidence method is property-based testing over 10,000 generated batches, and its outcome `pass` sits in a separate field.
