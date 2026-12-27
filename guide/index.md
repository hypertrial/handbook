# Handbook index

Start with the decision you need to make, then choose evidence for the specific property. Engineers can use this map directly. Agents should also read the [reporting rules](../AGENTS.md#2-reporting-rules-must).

The [coverage and evidence map](coverage.md) distinguishes chapter depth, linked evidence, review status, and open obligations.

Use [first adoption](adoption.md) for profiles, the [requirement register](requirements.md) for applicable IDs, and the [adoption trial](adoption-trial.md) for observations from a separate repository.

## First assurance walkthrough

1. Read the [bounded queue contract](../examples/bounded-queue/README.md#contract). Pick Q2 and identify the caller action, observable result, and capacity assumption.
2. [Run the queue case](../examples/bounded-queue/README.md#run-the-tests). Locate the full-queue counterexample for the deliberately defective control.
3. Read the [evidence report](../examples/bounded-queue/report.md) and record the property, artifact, method, assumptions, and bounds in the [report template](../templates/assurance-report.md). State what evidence you still need if submissions can overlap.
4. Run the [queue migration release case](../examples/queue-migration-release/README.md) to see how results for two properties support or block a release decision.

## Chapter catalogue

The [conformance map](conformance.md) connects the nine parts to the operating contract. The [Make v0.1.0 reference](make-v0.1.0.md) is available offline. The [Hypertrial terminology standard](https://github.com/hypertrial/standards/blob/68bf77a622e01aaa9d52e3a656daf7895c0b6b0fd8040a669b8f0c003d43c8a3/standards/terminology.md) governs data-investigation terms. Use the chapter requirements to assess a declared scope. The lifecycle, method, and specialist routes below remain available for readers who start from a decision.

### Part I — Foundations

- [01 · Software Assurance Principles](chapters/01-software-assurance-principles.md)
- [02 · Assurance Operating Model](chapters/02-assurance-operating-model.md)
- [03 · Risk and Assurance Levels](chapters/03-risk-and-assurance-levels.md)
- [04 · Human–Agent Collaboration](chapters/04-humanagent-collaboration.md)

### Part II — Repository Standards

- [05 · Repository Structure](chapters/05-repository-structure.md)
- [06 · Repository Interface](chapters/06-repository-interface.md)
- [07 · Documentation and Knowledge](chapters/07-documentation-and-knowledge.md)
- [08 · Development Environments](chapters/08-development-environments.md)
- [09 · Version Control](chapters/09-version-control.md)

### Part III — Software Specification and Design

- [10 · Requirements Engineering](chapters/10-requirements-engineering.md)
- [11 · Contracts and Invariants](chapters/11-contracts-and-invariants.md)
- [12 · Architecture and System Design](chapters/12-architecture-and-system-design.md)
- [13 · Failure and Threat Modelling](chapters/13-failure-and-threat-modelling.md)
- [14 · Implementation Standards](chapters/14-implementation-standards.md)

### Part IV — Verification and Evidence

- [15 · Verification Planning](chapters/15-verification-planning.md)
- [16 · Software Testing](chapters/16-software-testing.md)
- [17 · Static and Dynamic Analysis](chapters/17-static-and-dynamic-analysis.md)
- [18 · Formal Verification](chapters/18-formal-verification.md)
- [19 · Independent Review](chapters/19-independent-review.md)
- [20 · Evidence Management](chapters/20-evidence-management.md)
- [21 · Continuous Integration](chapters/21-continuous-integration.md)
- [22 · Agentic Verification Systems](chapters/22-agentic-verification-systems.md)

### Part V — Release and Operations

- [23 · Release Assurance](chapters/23-release-assurance.md)
- [24 · Deployment and Rollback](chapters/24-deployment-and-rollback.md)
- [25 · Observability](chapters/25-observability.md)
- [26 · Incident Management](chapters/26-incident-management.md)
- [27 · Continuous Assurance](chapters/27-continuous-assurance.md)
- [28 · Software Retirement](chapters/28-software-retirement.md)

<a id="part-vi-data-assurance"></a>

### Part VI — Data and Analytics Engineering Assurance

- [29 · Data Architecture](chapters/29-data-architecture.md)
- [30 · Data Contracts and Schemas](chapters/30-data-contracts-and-schemas.md)
- [31 · Data Ingestion](chapters/31-data-ingestion.md)
- [32 · Data Transformation](chapters/32-data-transformation.md)
- [33 · Analytics Engineering](chapters/33-analytics-engineering.md)
- [34 · Metrics and Semantic Layers](chapters/34-metrics-and-semantic-layers.md)
- [35 · Data Pipeline Orchestration](chapters/35-data-pipeline-orchestration.md)
- [36 · Data Verification and Reconciliation](chapters/36-data-verification-and-reconciliation.md)
- [37 · Data Storage and Evolution](chapters/37-data-storage-and-evolution.md)
- [38 · Query Engines and Optimizers](chapters/38-query-engines-and-optimizers.md)
- [39 · Open Standards and Interoperability](chapters/39-open-standards-and-interoperability.md)
- [40 · Streaming and Event Processing](chapters/40-streaming-and-event-processing.md)
- [41 · Data Lineage and Provenance](chapters/41-data-lineage-and-provenance.md)
- [42 · Data Observability](chapters/42-data-observability.md)
- [43 · Data Governance](chapters/43-data-governance.md)

<a id="part-vii-computational-assurance"></a>

### Part VII — Mathematical and Computational Assurance

- [44 · Numerical and Mathematical Computation](chapters/44-numerical-and-mathematical-computation.md)
- [45 · Statistical and Quantitative Research](chapters/45-statistical-and-quantitative-research.md)
- [46 · Scientific Computing](chapters/46-scientific-computing.md)

### Part VIII — Specialist Assurance

- [47 · Security and Privacy](chapters/47-security-and-privacy.md)
- [48 · Software Supply Chain](chapters/48-software-supply-chain.md)
- [49 · Distributed and Concurrent Systems](chapters/49-distributed-and-concurrent-systems.md)
- [50 · Reliability and Performance](chapters/50-reliability-and-performance.md)
- [51 · AI and ML Systems](chapters/51-ai-and-ml-systems.md)
- [52 · Safety-Critical Systems](chapters/52-safety-critical-systems.md)
- [53 · Usability and Accessibility](chapters/53-usability-and-accessibility.md)

### Part IX — Operational Reference

- [54 · Standard Templates](chapters/54-standard-templates.md)
- [55 · Reference Repositories](chapters/55-reference-repositories.md)
- [56 · Worked Assurance Cases](chapters/56-worked-assurance-cases.md)
- [57 · Assurance Anti-Patterns](chapters/57-assurance-anti-patterns.md)
- [58 · Repository Assessment](chapters/58-repository-assessment.md)

## Follow the lifecycle

| Decision | Primary reader or owner | Evidence to retain | Coverage |
|---|---|---|---|
| Does the requirement address the real need? | Product and stakeholders | Scenarios, measurable criteria, acceptance decision | [Requirements validation](core/requirements-validation.md) · Covered |
| Does the architecture address quality risks? | Engineering and quality leads | Quality scenarios, design tradeoffs, interface assumptions | [Quality and design](core/quality-and-design.md) · Covered |
| Does the artifact meet a stated property? | Implementer and verifier | Method findings, bounds, reproducible artifacts | [Evidence methods](#choose-an-evidence-method) · Covered |
| Does the assembled evidence support a decision? | Reviewer and decision owner | Claims, reasoning, evidence, open risks | [Assurance cases](core/assurance-cases.md) · Covered |
| Does the decision need independent assessment? | Assurance lead and independent reviewer | Scope, independence, findings and dispositions | [Independent assurance](core/independent-assurance.md) · Covered |
| Can the release proceed and how will it be watched? | Release and operations owners | Release identity, gates, health signals, rollback criteria | [Release and operations](core/release-and-operations.md) · Covered |
| What changes, and what evidence needs refreshing? | Maintainer and service owner | Baselines, impact analysis, retention and retirement records | [Change and retirement](core/change-and-retirement.md) · Covered |

## Choose an evidence method

| Question | Method and guide |
|---|---|
| What must hold and who must establish it? | Contracts and invariants in [claims and specifications](01-claims-and-specifications.md) |
| Is the expected behavior observed on concrete or generated inputs? | Oracles, suites, generation, and coverage in [testing](02-testing.md) |
| Can a large input search find a failure? | Harnesses and campaign bounds in [fuzzing](03-fuzzing.md) |
| What follows from the language semantics or type system? | Semantics, types, abstract interpretation and proofs in [logic, semantics, and types](04-logic-semantics-types.md) |
| What does a formula or symbolic path check establish? | SAT, SMT and symbolic execution in [automated reasoning](05-automated-reasoning.md) |
| How do the implementation and contract connect in a proof? | Verification conditions, invariants, termination and heap reasoning in [deductive verification](06-deductive-verification.md) |
| Can a state machine or concurrent system violate an invariant or progress property? | Temporal logic, model checking and concurrency in [temporal, concurrent, certified](07-temporal-concurrent-certified.md) |
| How do these results fit together? | Traceability, residual risk and evidence limits in [assurance and reporting](08-assurance-and-reporting.md) |
| What should the final result say? | [Reporting rules](../AGENTS.md#2-reporting-rules-must) and [assurance report template](../templates/assurance-report.md) |

Use [evidence quality](core/evidence-quality.md) for stronger oracles, statistics, analyzer triage and model correspondence. Use [operational decisions](core/operational-decisions.md) for supplier evidence, exceptions, recovery drills and reopening a release.

## Specialist tracks

| Track | Worked scope | Evidence boundary | Depth |
|---|---|---|---|
| [Formal methods and concurrency](tracks/formal-methods.md) | Bounded FIFO histories, a sequential proof, and a weak-memory lab | Sequential model theorem, bounded Python comparison, and two memory models | Introductory |
| [Security, privacy, and supply chain](tracks/security-and-privacy.md) | Synthetic release policy, tenant access, audit privacy, and CycloneDX fixtures | Named in-memory operations and declared release policy | Introductory |
| [Safety-critical and regulated systems](tracks/safety-critical.md) | Simulated watchdog deadline, FAA and FDA public-source maps | Toy timing model, with separate hardware and certification evidence needed | Introductory |
| [Reliability, resilience, and performance](tracks/reliability-and-performance.md) | Restart, duplicate delivery, migration replay and paired measurement | Fixed scenarios and samples | Introductory |
| [Data assurance](tracks/data-assurance.md) | Queue-event reconciliation, SQLite backup and restore, and data retirement | Synthetic records and one local database scenario | Introductory |
| [AI system assurance](tracks/ai-assurance.md) | Subgroup recall and offline replay of an agent decision gate | Synthetic labels, proposals and effects | Introductory |
| [Usability and accessibility](tracks/usability-and-accessibility.md) | Automated form semantics, focus, and feedback | Named browser versions, viewports and actions | Introductory |

See [advanced topics](09-advanced-topics.md) for language verification, mathematical foundations, and information-flow and side-channel properties. The cases below give the exact status and bounds of each check.

## Worked evidence

| Case | Decision it illustrates |
|---|---|
| [Bounded work queue](../examples/bounded-queue/README.md) | Accept the artifact for bounded sequential queue behavior |
| [Data assurance](../examples/data-assurance/README.md) | Publish a reconciled dataset or quarantine findings and hold a decision |
| [Formal concurrency](../examples/formal-concurrency/README.md) | Check observed histories and evaluate a weak-memory model |
| [FIFO proof and trace comparison](../examples/queue-fifo-proof/README.md) | Review a model theorem and separately compare the implementation on fixed traces |
| [Supply-chain review](../examples/supply-chain-review/README.md) | Accept or hold an artifact based on specified inventory and evidence checks |
| [Safety watchdog](../examples/safety-watchdog/README.md) | Decide which hazard-control claim the simulated deadline evidence supports |
| [Reliability and recovery](../examples/reliability-recovery/README.md) | Retry work, reconcile migrated records and decide whether rollback preserves data |
| [Queue migration release](../examples/queue-migration-release/README.md) | Proceed with rollout, hold for an identity mismatch, or block a rollback that would lose data |
| [Persistent migration and restore](../examples/persistent-migration/README.md) | Check an interrupted SQLite backfill and accept recovery to a declared point |
| [Data retirement](../examples/data-retirement/README.md) | Revoke modeled access and confirm scoped deletion and a retention exception |
| [Offline agent assurance](../examples/agent-assurance/README.md) | Accept a scoped proposal or reject it for evidence or authority reasons |
| [Tenant reads and audit privacy](../examples/tenant-privacy/README.md) | Check owned and denied reads and record scoped audit evidence |
| [Accessibility review](../examples/accessibility-review/README.md) | Assess the observed form labels, keyboard action and feedback within an automated browser check |

Use the [report template](../templates/assurance-report.md) for your own artifact.

### Reference cases from the operating standard

For a first end-to-end adoption, start with [financial attribution](../examples/financial-attribution/README.md), then reproduce [scientific analysis](../examples/scientific-analysis/README.md), and finally evaluate [a candidate change to that analysis](../examples/ai-generated-change/README.md). Read the case reports for check results, limits, retained evidence, and decisions.

| Reference case | Assurance decision |
|---|---|
| [Lakehouse compaction](../examples/lakehouse-compaction/README.md) | Accept a compaction that preserves logical contents and respects concurrent snapshot changes |
| [SQL optimizer rewrite](../examples/sql-optimizer-rewrite/README.md) | Accept a scoped rewrite whose typed results match an independent oracle |
| [Financial attribution](../examples/financial-attribution/README.md) | Reconcile integer-cent allocations and rounding residuals |
| [Incremental dbt model](../examples/incremental-dbt/README.md) | Accept an incremental result that matches a full rebuild at the same cutoff |
| [Bitcoin analytics](../examples/bitcoin-analytics/README.md) | Accept canonical-branch analytics after a synthetic reorganization |
| [Prediction market data](../examples/prediction-market-data/README.md) | Publish inputs supported by complete point-in-time and resolution evidence |
| [Quantitative backtesting](../examples/quantitative-backtesting/README.md) | Report held-out results for features available at decision time |
| [Scientific analysis](../examples/scientific-analysis/README.md) | Accept numerical reproducibility for a declared tolerance and protocol |
| [AI-generated change](../examples/ai-generated-change/README.md) | Accept a candidate against its approved contract and fresh evidence |

See the [data and AI overview](tracks/data-and-ai.md), [references](references.md) for source editions and scope, the [review record](review-record.md) for independent evidence, the [audit ledger](audit-findings.md) for reviewed findings and dispositions, and the [source-check replay](evidence-refresh.md) for refreshed example fingerprints.
