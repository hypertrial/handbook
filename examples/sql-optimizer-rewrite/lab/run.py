"""Execute two equivalent SQL queries and a known-bad control in both engines."""

import duckdb
from datafusion import SessionContext
import pyarrow as pa


ROWS = [("a", 2), ("a", 2), ("b", None), (None, 3), ("b", -1)]
EXPECTED = [("a", 4), ("b", -1)]
ORIGINAL = "select k, sum(v) as total from source where k is not null and v is not null group by k order by k"
REWRITTEN = "select k, sum(v) as total from (select k, v from source where v is not null) where k is not null group by k order by k"
BAD = "select k, sum(v) as total from (select distinct k, v from source) where k is not null and v is not null group by k order by k"


def main():
    table = pa.table(
        {
            "k": pa.array([row[0] for row in ROWS], type=pa.string()),
            "v": pa.array([row[1] for row in ROWS], type=pa.int64()),
        }
    )
    context = SessionContext()
    context.register_record_batches("source", [table.to_batches()])
    connection = duckdb.connect(":memory:")
    connection.register("source", table)
    for query in (ORIGINAL, REWRITTEN, BAD):
        arrow = context.sql(query).to_arrow_table().to_pylist()
        datafusion = [(row["k"], row["total"]) for row in arrow]
        duck = connection.execute(query).fetchall()
        assert datafusion == duck, (datafusion, duck)
        if query == BAD:
            assert datafusion != EXPECTED
        else:
            assert datafusion == EXPECTED, datafusion
    print(
        "DataFusion and DuckDB matched the independent expected rows and detected DISTINCT control"
    )


if __name__ == "__main__":
    main()
