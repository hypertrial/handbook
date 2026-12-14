# SQL optimizer rewrite

This case compares an original grouped query and a predicate-pushdown rewrite on the same synthetic rows. The independent expected output is `[("a", 4), ("b", -1)]`. The `DISTINCT` control removes a duplicate before aggregation and must differ. The [report](report.md) gives evidence and bounds.

## Requirements

- **SQL1** · Both queries return the expected groups and integer sums with explicit output order.
- **SQL2** · Duplicate rows retain their multiplicity, null keys are excluded, and null amounts do not contribute.
- **SQL3** · The same expected-result oracle rejects a rewrite that drops duplicates.

The fixture covers five rows with a duplicate, null key, null value, and negative integer. SQL strings use a common supported subset. The results concern this input and these engine versions. The lab does not cover floating point, decimal rounding, locale, arbitrary query plans, or broader SQL equivalence.

## Run

```sh
python3 -m unittest discover -s examples/sql-optimizer-rewrite -v
HANDBOOK_PYTHON=python3.12 bash examples/sql-optimizer-rewrite/lab/run.sh
```

The lab installs the versions in [requirements.txt](lab/requirements.txt) into a temporary virtual environment and executes both queries and the control on DataFusion and DuckDB. It needs Python 3.12, network access to PyPI, and compatible wheels. Transitive dependencies are resolved at installation. The SQL engines, Arrow, fixture construction, and expected output are trusted. The illustrative query owner accepts these fixed-query results for instruction and reopens the case on a query, fixture, engine, or assumption change.
