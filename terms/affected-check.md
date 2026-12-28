---
id: affected-check
term: Affected check
family: standards
see: [required-check, baseline-revision]
standard: continuous-integration#terms
---
Definition: A specialist check that selection logic runs because a change may affect its inputs.

Example: A commit that edits `schema/orders.json` selects the `schema-diff` check, which compares the schema with its copy at baseline revision 9f3c2ab6d1e480a57c23f9b0e8d4a17c65b2e390. The same commit does not select the browser suite, because none of its inputs changed.
