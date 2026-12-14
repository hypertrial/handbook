# Requirement register

[Handbook index](index.md) · [Adoption workflow](adoption.md) · [Versioned requirement register](requirements.json)

The checked-in chapters at the selected Git revision define the rules. The schema version 1 field `notion_baseline` preserves the original import date for existing consumers. Use the Git commit or package manifest to identify the current source. The generator works offline.

The register binds stable IDs to canonical chapter behavior and source links. Each entry gives the applicability context, suggested accountable role, evidence to examine, gate rule, and invalidation conditions. It describes the evidence to obtain when adopting a requirement. Use the owning repository's assurance case to record the actual result, accountable owner, and decision.

Existing chapter IDs that refer to a shared rule resolve through the register's `references` list. Use the canonical ID for new claims. The reference retains the chapter's stable entry point and leaves the rule and gate definition in one place.

Before material work, choose the profile and record the applicable IDs, owner, test or review, criterion, bounds, result artifact, and decision authority. Scope-based exclusions carry reasons. An evidence gap on an applicable obligation leaves it unsatisfied. The same ID follows the requirement from specification and implementation through checks, CI, exceptions, and releases. Use `DATA-INCR-001` when reconciling an incremental result with a full rebuild under a declared temporal policy.

Change the requirement in its canonical chapter and review applicability, evidence, gate, and invalidation together. From the standalone bundle or repository root, run `make setup` and use `.venv/bin/python scripts/requirements.py --write` to regenerate the register. `make verify` checks the register against the chapter source. A changed requirement can invalidate previously accepted evidence even when the implementation bytes are identical.
