---
id: evidence-kind
term: Evidence kind
family: standards
see: [property-based-testing, formal-verification]
standard: claims-and-evidence#terms
---
Definition: The named method class by which evidence was produced, drawn from the evidence-kind table in the claims-and-evidence standard.

Example: An evidence record for `parse_amount` names `property-tested` as its evidence kind, with a generator of 5,000 strings and a note that the generator never emits non-ASCII digits. A separate evidence record for a review of the same code names the kind `reviewed`.
