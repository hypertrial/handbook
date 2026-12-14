# Tenant read and audit assurance report

## Component and assumed specification

The working tree based on `311007de33c02f4730f9cb58410d2d32c721b24d` contains the [store](access.py) and [test harness](test_access.py). The [case requirements](README.md#assumed-requirements) specify TP1 owned reads, TP2 denied cross-tenant reads, and TP3 audit records without synthetic payloads.

| Artifact | SHA-256 |
|---|---|
| Store | `00304aa5bb395035732d4149949253990643fd6697c3cca9e0305e25bf3613d9` |
| Harness | `5794e33e60166c8892cc41728857eced6b9aff5e21fe03471dfbbe05fe6c612e` |

## Evidence

On macOS 27.2.1 arm64, `python3 -m unittest discover -s examples/tenant-privacy -v` ran five tests with no failures or skips on CPython 3.12.16 and again on CPython 3.13.18. There are no generated cases or random seeds.

| Property | Evidence kind | Outcome and bounds |
|---|---|---|
| TP1 | tested | One owned record per tenant returned the expected synthetic payload. |
| TP2 | tested | Both cross-tenant reads and one missing-record read returned no payload. The same oracle rejected one control that removed the tenant boundary. |
| TP3 | tested | Four audit entries matched their expected actor, target, record ID, and outcome, and neither synthetic payload appeared in their JSON encoding. The same oracle rejected controls that inserted a payload or changed the actor field. |

The tests trust CPython, their fixture data and assertions, and the supplied actor tenant. Tenant identifiers and record IDs are logged. The tests do not assess authentication, other roles or operations, log access controls or retention, external services, persistence, or payloads beyond the two fixture strings.

## Decision and residual risk

The synthetic service owner may use these checks as an illustration of the stated bounded properties. The privacy owner needs separate evidence for classification, access to audit events, and retention in a deployment. Reopen the assessment when the access rules, audited fields, fixtures, or runtime changes.
