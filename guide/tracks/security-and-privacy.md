# Security, privacy, and supply chain

[Handbook index](../index.md) · [Requirements validation](../core/requirements-validation.md) · [Release and operations](../core/release-and-operations.md)

Security and privacy assurance connect assets, data flows, intended access, and potential harms to evidence and operational responsibilities. Use this track during design, procurement, changes to sensitive flows, and release.

## Workflow

1. Identify assets, data subjects, entry points, trust boundaries, dependencies, and intended retention and access. Agree on security and privacy requirements with owners.
2. Model threats and privacy harms, including misuse and accidental disclosure. Prioritize by plausible impact and exposure. Record assumptions and the scope of the assessment.
3. Map controls to claims. Review authorization, secrets handling, encryption choices, logging, deletion, and data minimization against the chosen requirements. Check how failures are detected and handled.
4. Inventory dependencies and build inputs. Review known vulnerabilities, source provenance, build permissions, artifacts, and third-party updates. Record exceptions and owners.
5. Use authorized defensive review and tests against a scoped environment. Record test cases, versions, tools, findings, unresolved vulnerabilities, and remediation decisions. Reassess on changes and disclosures.

Security testing and information-flow proofs address different claims. See [information flow](../09-advanced-topics.md) and [assurance cases](../core/assurance-cases.md). Retention and deletion guarantees require evidence covering backups, integrations, and operational procedures where applicable.

## Hypothetical example

A team plans to check whether the account API at revision R rejects cross-tenant reads and updates on three selected endpoints for two tenant identities in staging. If all listed cases pass, the release owner can consider that bounded test result alongside a design review. It assumes staging permissions match production. Other endpoints, administrator paths, cached exports, and compromised credentials remain unexamined. A known-bad authorization control should make at least one test fail. No execution is claimed here.

## References

- [NIST SP 800-218, Secure Software Development Framework 1.1](https://csrc.nist.gov/pubs/sp/800/218/final), particularly preparation, protection, production, and vulnerability response.
- [NIST Privacy Framework 1.0](https://www.nist.gov/privacy-framework/privacy-framework), privacy risk management across the lifecycle.

## Worked release review

The [tenant reads and audit privacy case](../../examples/tenant-privacy/README.md) exercises two owned records, both directions of denied cross-tenant reads, and controls for private payload handling in audit records. It states its independently supplied tenant assumption and the remaining need for deployment identity and log-access evidence.

The [release evidence case](../../examples/supply-chain-review/README.md) exercises missing components, a digest mismatch, expired exceptions, and retention findings. Its CycloneDX lab checks two schema fixtures. The report separates the properties of each check and identifies the release and privacy owners. A real build inventory and authenticated provenance remain separate evidence.
