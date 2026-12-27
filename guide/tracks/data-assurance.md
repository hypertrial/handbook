# Data assurance

[Handbook index](../index.md) · [AI system assurance](ai-assurance.md) · [Release and operations](../core/release-and-operations.md)

Use data assurance to decide whether records are fit for a specified use, whether a transformation preserved the intended meaning, or whether a dataset can be recovered at an agreed point. State the population, identity rule, and authoritative source before interpreting observations.

## Workflow

1. Record source, purpose, allowed use, schema version, time window, units, and ownership. Define what an absent value means and which rows, states, or groups are in scope.
2. Define invariants for identity, content, freshness, completeness, and ordering. Record lineage across transformations so a discrepancy can be traced to its source.
3. Exercise representative valid, invalid, duplicate, and late inputs. Reconcile expected and stored state independently. A count check can miss an equal-count substitution. Keep enough quarantine evidence to support disposition and replay.
4. For persistent data, state the replay boundary and recovery point. Reopen the store after an interruption and exercise a restore into a fresh store. Compare identities and contents to the declared expected snapshot.
5. Assign owners for corrections, access, retention, and monitoring. Treat distribution changes and small-sample alerts as investigation signals. State what evidence would support a population-level conclusion.

## Worked evidence

- [Queue event data](../../examples/data-assurance/README.md) checks identity reconciliation, schema evolution, quarantine, and drift screening on synthetic inputs.
- [Queue migration release](../../examples/queue-migration-release/README.md) combines snapshot comparisons and modeled rollback preservation into a release decision.
- [Persistent migration and restore](../../examples/persistent-migration/README.md) reopens SQLite after an interruption, replays the backfill, and checks state at an explicit backup point.
- [Data retirement](../../examples/data-retirement/README.md) checks revocation, deletion from a primary store and one projection, and retention of one authorized exception.

## Evidence limits

Source attribution and restore scope are assumptions unless separately checked. A fixture may demonstrate an invariant violation or a correct result on listed rows. Evidence for production lineage, scale, retention, or service-wide availability requires representative configurations and owners.

## References

See [evidence quality](../core/evidence-quality.md) for sampling and oracle design, and [operational decisions](../core/operational-decisions.md) for recovery drills and reassessment.

The [Hypertrial terminology standard](https://github.com/hypertrial/standards/blob/68bf77a622e01aaa9d52e3a656daf7895c0b6b0fd8040a669b8f0c003d43c8a3/standards/terminology.md) governs data-investigation terms.
