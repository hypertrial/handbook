"""Exercise an Iceberg rewrite and a stale rewrite commit in local Spark."""

from collections import Counter
import os
from pathlib import Path
import tempfile

from pyspark.sql import SparkSession


def main():
    jar = Path(os.environ["ICEBERG_RUNTIME_JAR"]).resolve()
    with tempfile.TemporaryDirectory(prefix="assurance-iceberg-") as directory:
        warehouse = Path(directory) / "warehouse"
        spark = (
            SparkSession.builder.master("local[2]")
            .appName("assurance-iceberg")
            .config("spark.ui.enabled", "false")
            .config("spark.jars", str(jar))
            .config("spark.sql.shuffle.partitions", "2")
            .config(
                "spark.sql.extensions",
                "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions",
            )
            .config("spark.sql.catalog.local", "org.apache.iceberg.spark.SparkCatalog")
            .config("spark.sql.catalog.local.type", "hadoop")
            .config("spark.sql.catalog.local.warehouse", str(warehouse))
            .getOrCreate()
        )
        try:
            spark.sql("CREATE NAMESPACE local.demo")
            spark.sql(
                "CREATE TABLE local.demo.events (id INT, value STRING) USING iceberg"
            )
            for query in ("(1, 'a')", "(1, 'a')", "(2, NULL)"):
                spark.sql(f"INSERT INTO local.demo.events VALUES {query}")
            jvm = spark._jvm
            tables = jvm.org.apache.iceberg.hadoop.HadoopTables(
                spark._jsc.hadoopConfiguration()
            )
            table = tables.load(str(warehouse / "demo/events"))

            def data_files(selected_table):
                tasks = selected_table.newScan().planFiles()
                files = jvm.java.util.HashSet()
                iterator = tasks.iterator()
                while iterator.hasNext():
                    files.add(iterator.next().file())
                tasks.close()
                return files

            old_files = data_files(table)
            assert old_files.size() >= 2
            spark.sql(
                "CREATE TABLE local.demo.replacement (id INT, value STRING) USING iceberg"
            )
            spark.sql(
                "INSERT INTO local.demo.replacement VALUES (1, 'a'), (1, 'a'), (2, NULL)"
            )
            replacement_table = tables.load(str(warehouse / "demo/replacement"))
            replacement_files = data_files(replacement_table)
            assert replacement_files.size() > 0
            prepared = table.newRewrite()
            prepared.rewriteFiles(old_files, replacement_files)
            stale_rewrite = table.newRewrite()
            stale_rewrite.rewriteFiles(old_files, jvm.java.util.HashSet())
            spark.sql("INSERT INTO local.demo.events VALUES (3, 'later')")
            before = Counter(
                tuple(row)
                for row in spark.sql("SELECT * FROM local.demo.events").collect()
            )
            assert before == Counter([(1, "a"), (1, "a"), (2, None), (3, "later")])
            prepared.commit()
            spark.catalog.refreshTable("local.demo.events")
            after = Counter(
                tuple(row)
                for row in spark.sql("SELECT * FROM local.demo.events").collect()
            )
            assert after == before
            try:
                stale_rewrite.commit()
            except Exception as error:
                if "ValidationException" not in str(error):
                    raise
                print("stale rewrite rejected with ValidationException")
            else:
                raise AssertionError("stale rewrite unexpectedly committed")
            assert (
                Counter(
                    tuple(row)
                    for row in spark.sql("SELECT * FROM local.demo.events").collect()
                )
                == before
            )
            pre_compact_files = spark.sql(
                "SELECT count(*) FROM local.demo.events.files"
            ).first()[0]
            spark.sql(
                "CALL local.system.rewrite_data_files(table => 'demo.events', options => map('min-input-files', '2'))"
            ).collect()
            after_compact_files = spark.sql(
                "SELECT count(*) FROM local.demo.events.files"
            ).first()[0]
            assert after_compact_files < pre_compact_files, (
                pre_compact_files,
                after_compact_files,
            )
            assert (
                Counter(
                    tuple(row)
                    for row in spark.sql("SELECT * FROM local.demo.events").collect()
                )
                == before
            )
            print(
                "compaction preserved rows, retained intervening append, and rejected stale rewrite"
            )
        finally:
            gateway = spark.sparkContext._gateway
            spark.stop()
            gateway.shutdown()
            gateway.proc.terminate()
            gateway.proc.wait(timeout=30)


if __name__ == "__main__":
    main()
