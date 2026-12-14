# Lakehouse compaction

This case specifies preservation of logical rows through a file rewrite. The portable oracle compares multisets of complete rows, including duplicate records and nulls. The modeled release owner holds the rewrite if rows are lost or invented. The [report](report.md) identifies the runs and limits.

## Requirements

- **LC1** · A rewrite preserves every typed row and its multiplicity.
- **LC2** · An append committed after a rewrite has selected files remains visible after a successful rewrite.
- **LC3** · A rewrite that tries to remove files already replaced by another rewrite fails without changing the table.

The synthetic source is assumed authoritative. Equality concerns the listed schema only. The portable fixtures witness LC1 and the failure control. The specialist lab stages an Iceberg file rewrite against an old snapshot, commits an append, then commits the staged rewrite and rejects a competing stale rewrite. Replacement files come from a separate local table with the same schema and unpartitioned specification. It then invokes the Spark compaction procedure. It does not establish behavior for all concurrent schedules or catalog implementations.

## Run

From the handbook root:

```sh
python3 -m unittest discover -s examples/lakehouse-compaction -v
HANDBOOK_PYTHON=python3.12 bash examples/lakehouse-compaction/lab/run.sh
```

The lab installs pinned PySpark into a temporary virtual environment, retrieves Iceberg Spark runtime 1.8.1 over HTTPS, and checks its SHA-512 against Maven metadata. It needs Python 3.12 or 3.13, Java 17, network access to PyPI and Maven Central, and a supported local Spark platform. Python transitive dependencies are resolved by pip. The artifact, Maven digest, Spark, JVM, local filesystem, and oracle are trusted. All table files are temporary.

The [report](report.md) distinguishes portable results from the lab outcome. Reopen when the table implementation, schema, fixtures, lab version, or claim changes.
