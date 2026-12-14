# Assurance case

Use this shared record for a material claim. A small experiment may use a short
case. Link a separate evidence record for each method and result.

## Claim

- Stable claim ID, accountable owner and intended use
- Artifact revision, system boundary and acceptance criteria
- Applicable requirement IDs and their status

## Argument

Explain how each evidence item relates to the claim and why the combined evidence
is sufficient for the decision. State how the oracle and checker target the
approved property and actual revision. Identify validation of the intended need
separately from conformance to the specification.

## Evidence

| Requirement ID | Artifact and contract/data revisions | Environment, method and configuration | Expected and actual result | Attributable evidence and limits |
|---|---|---|---|---|
| | | | | |

Record each check result as pass, fail, error, inconclusive or not run. Record
requirement status independently as satisfied, unsatisfied, or not applicable
with a scope-based reason. Include tool versions, commands, bounds, known-bad
controls and trusted components appropriate to the method.

## Assumptions and counterevidence

- Dependencies, operating conditions, domain and environmental assumptions
- Conflicting evidence, failed controls, unknowns and their effect on the claim
- Evidence needed to resolve each material open item and its owner

## Decision

- Owner, authority and decision of proceed, hold or reject, with rationale
- Residual risk, scope, conditions and any linked waiver with expiry
- Reopening triggers and the evidence to rerun when they occur
- Independent reviewer, qualifications, findings and disposition when applicable
