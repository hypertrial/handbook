# 55 · Reference Repositories

[Handbook index](../index.md)

## Objective and scope

This chapter guides teams adopting and assessing a representative project layout. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH55-R01 MUST.** Document the repository purpose, setup, test entry points, contract and evidence locations for each reference.
- **CH55-R02 MUST.** Identify which features and claims the repository actually demonstrates and preserve reproducible revisions.
- **CH55-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

A reference must state its supported technologies, the exact properties it demonstrates and instructions for a clean execution. Keep synthetic examples labeled with their limits.

### Technology reference map

The following technologies illustrate the standard. Each case report is the
source for actual run outcomes, revisions and trusted components. A lab recipe
alone is an open execution obligation.

| Technology | Reference and evidence boundary | Open gap |
|---|---|---|
| [Apache Iceberg](https://iceberg.apache.org/docs/latest/) | The [lakehouse case](../../examples/lakehouse-compaction/README.md) has a portable row-multiset oracle and a local Spark/Iceberg lab for compaction, append and stale rewrite. | Follow the [report](../../examples/lakehouse-compaction/report.md) for the lab's actual outcome. Other schedules, catalogs and deployment configurations need evidence. |
| [Apache Polaris](https://polaris.apache.org/) | Catalog concepts support the storage and authorization guidance in [data storage and evolution](37-data-storage-and-evolution.md). | No Polaris catalog, transaction or authorization run is recorded in these cases. |
| [Apache DataFusion](https://datafusion.apache.org/) | The [SQL case](../../examples/sql-optimizer-rewrite/README.md) compares two queries and a faulty rewrite on fixed rows. | See its [report](../../examples/sql-optimizer-rewrite/report.md) for engine version and tested input. Broader SQL and optimizer behavior remain open. |
| [DuckDB](https://duckdb.org/docs/) | The SQL case compares the same fixed query results, and the [dbt case](../../examples/incremental-dbt/README.md) uses a local DuckDB adapter. | See the case reports for actual versions and bounds. Distributed and production workloads remain open. |
| [Polars](https://docs.pola.rs/) | The computation guidance discusses cross-engine semantics in [query engines and optimizers](38-query-engines-and-optimizers.md). | No Polars execution is recorded in these cases. |
| [dlt](https://dlthub.com/docs/) | The [ingestion chapter](31-data-ingestion.md) defines source, cursor, completeness and replay obligations applicable to ingestion tools. | No dlt pipeline run is recorded in these cases. |
| [Dagster](https://docs.dagster.io/) | The [orchestration chapter](35-data-pipeline-orchestration.md) defines task, retry and recovery obligations. | No Dagster orchestration run is recorded in these cases. |
| [dbt](https://docs.getdbt.com/) | The [incremental case](../../examples/incremental-dbt/README.md) defines a pinned dbt/DuckDB lab comparing incremental and full refresh results. | Follow the [report](../../examples/incremental-dbt/report.md) for observed runs. Production sources, other adapters and crash recovery need evidence. |
| [OpenLineage](https://openlineage.io/docs/) | The [lineage chapter](41-data-lineage-and-provenance.md) defines run-bound provenance. The incremental case checks local source, staged-input and output hashes with its cutoff. | The local check does not emit or validate OpenLineage events or identify a transformation revision or run. |
| [Lean 4](https://lean-lang.org/documentation/) | The [FIFO proof](../../examples/queue-fifo-proof/README.md) checks a sequential model theorem and separately compares fixed Python traces. | See the [report](../../examples/queue-fifo-proof/report.md) for proof assumptions and finite implementation comparison. Concurrent implementation refinement remains open. |
| [Z3](https://github.com/Z3Prover/z3) | The [automated reasoning guide](../05-automated-reasoning.md) explains solver outcomes and encoding boundaries. | No runnable solver-to-artifact case is recorded here. |
| Mentat | The [AI-generated change case](../../examples/ai-generated-change/README.md) demonstrates offline contract and evidence checks without invoking Mentat. | Mentat integration and its protected policy and deployment controls need separate qualification. |

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Choose a reference case.
2. Inspect structure and commands.
3. Execute checks from a clean environment.
4. Compare resulting evidence with its stated claims.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A sample repository is described as production qualified without deployment evidence.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The bounded-queue case checks FIFO order, capacity and rejection on 121 enumerated traces at capacity two and focused boundary cases. Its controls include deliberately defective queues. Read the report for exact observed outcomes and use the result only for the specified sequential model and executions. See the [case](../../examples/bounded-queue/README.md) and [evidence report](../../examples/bounded-queue/report.md).

## References

[Related guidance](../index.md) · [Assurance report template](../../templates/assurance-report.md)
