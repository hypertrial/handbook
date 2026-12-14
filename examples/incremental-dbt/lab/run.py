"""Execute dbt in a temporary project and compare incremental and full tables."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import duckdb


HERE = Path(__file__).resolve().parent


def main():
    with tempfile.TemporaryDirectory(prefix="assurance-dbt-") as directory:
        root = Path(directory)
        project = root / "project"
        shutil.copytree(HERE / "project", project)
        database = root / "example.duckdb"
        (root / "profiles.yml").write_text(
            "assurance_example:\n  target: local\n  outputs:\n    local:\n"
            f"      type: duckdb\n      path: '{database}'\n      schema: main\n      threads: 1\n"
        )
        env = {**os.environ, "DBT_SEND_ANONYMOUS_USAGE_STATS": "false"}

        def dbt(*args, check=True):
            return subprocess.run(
                [
                    "dbt",
                    *args,
                    "--project-dir",
                    str(project),
                    "--profiles-dir",
                    str(root),
                    "--no-use-colors",
                ],
                env=env,
                check=check,
            )

        def rows():
            with duckdb.connect(str(database), read_only=True) as connection:
                return connection.execute(
                    "select id, event_time, observed, version, value, _cutoff from main_main.events order by id"
                ).fetchall()

        dbt("seed", "--full-refresh")
        empty = dbt("run", "--vars", '{"cutoff": 0}', check=False)
        assert empty.returncode != 0
        dbt("run", "--vars", '{"cutoff": 1}')
        assert rows() == [("a", 1, 1, 1, 5, 1)]
        dbt("run", "--vars", '{"cutoff": 3}')
        incremental = rows()
        expected = [("a", 1, 3, 2, 8, 3), ("b", 2, 2, 1, 3, 3), ("c", 1, 3, 1, 9, 3)]
        assert incremental == expected, incremental
        dbt("run", "--vars", '{"cutoff": 3}')
        assert rows() == incremental
        rejected = dbt("run", "--vars", '{"cutoff": 1}', check=False)
        assert rejected.returncode != 0
        assert rows() == incremental
        seed = project / "seeds/input_events.csv"
        original_seed = seed.read_text(encoding="utf-8")
        seed.write_text(
            "\n".join(
                line for line in original_seed.splitlines() if not line.startswith("c,")
            )
            + "\n",
            encoding="utf-8",
        )
        dbt("seed", "--full-refresh")
        removed = dbt("run", "--vars", '{"cutoff": 3}', check=False)
        assert removed.returncode != 0
        assert rows() == incremental
        seed.write_text(original_seed, encoding="utf-8")
        dbt("seed", "--full-refresh")
        dbt("run", "--full-refresh", "--vars", '{"cutoff": 3}')
        assert rows() == incremental
        stale = [("a", 1, 1, 1, 5, 3), *incremental[1:]]
        assert stale != incremental
        print(
            "dbt incremental, replay and full refresh matched the expected rows; stale control rejected"
        )


if __name__ == "__main__":
    main()
