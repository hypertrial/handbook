import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).parent


class CommandTests(unittest.TestCase):
    def test_pipeline_and_bounded_backfill(self):
        with tempfile.TemporaryDirectory() as directory:

            def run(*args):
                return subprocess.run(
                    [
                        sys.executable,
                        str(ROOT / "data.py"),
                        *args,
                        "--work-dir",
                        directory,
                    ],
                    capture_output=True,
                    text=True,
                )

            for command in (
                "ingest",
                "validate-data",
                "transform",
                "reconcile",
                "lineage",
                "test-data",
                "test-incremental",
                "test-recovery",
            ):
                result = run(command)
                self.assertEqual(result.returncode, 0, result.stderr)
            self.assertNotEqual(run("backfill").returncode, 0)
            self.assertEqual(
                run("backfill", "--start", "2", "--end", "3").returncode, 0
            )
            target = Path(directory) / "target.json"
            rows = json.loads(target.read_text())
            rows["a"]["value"] = -1
            target.write_text(json.dumps(rows))
            self.assertNotEqual(run("reconcile").returncode, 0)

    def test_lineage_rejects_changed_source_cutoff_and_output_without_writes(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory) / "work"
            input_file = Path(directory) / "events.csv"
            input_file.write_bytes(
                (ROOT / "lab/project/seeds/input_events.csv").read_bytes()
            )

            def run(command, cutoff=3):
                return subprocess.run(
                    [
                        sys.executable,
                        str(ROOT / "data.py"),
                        command,
                        "--work-dir",
                        str(work),
                        "--source",
                        str(input_file),
                        "--cutoff",
                        str(cutoff),
                    ],
                    capture_output=True,
                    text=True,
                )

            self.assertEqual(run("ingest").returncode, 0)
            self.assertEqual(run("transform").returncode, 0)
            self.assertEqual(run("lineage").returncode, 0)
            expected = {p.name: p.read_bytes() for p in work.iterdir()}
            self.assertNotEqual(run("lineage", 2).returncode, 0)
            self.assertEqual({p.name: p.read_bytes() for p in work.iterdir()}, expected)
            input_file.write_text(input_file.read_text() + "d,4,4,1,2\n")
            self.assertNotEqual(run("lineage").returncode, 0)
            self.assertNotEqual(run("transform").returncode, 0)
            self.assertEqual({p.name: p.read_bytes() for p in work.iterdir()}, expected)
            input_file.write_bytes(
                (ROOT / "lab/project/seeds/input_events.csv").read_bytes()
            )
            (work / "target.json").write_text("{}")
            altered = {p.name: p.read_bytes() for p in work.iterdir()}
            self.assertNotEqual(run("lineage").returncode, 0)
            self.assertEqual({p.name: p.read_bytes() for p in work.iterdir()}, altered)

    def test_backfill_rejects_existing_target_without_watermark_without_writes(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            command = [sys.executable, str(ROOT / "data.py"), "--work-dir", directory]
            for operation in ("ingest", "transform"):
                subprocess.run([*command, operation], check=True, capture_output=True)
            (work / "watermark.json").unlink()
            before = {path.name: path.read_bytes() for path in work.iterdir()}
            result = subprocess.run(
                [*command, "backfill", "--start", "1", "--end", "3"],
                capture_output=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"no cutoff watermark", result.stderr)
            self.assertEqual(
                {path.name: path.read_bytes() for path in work.iterdir()}, before
            )

    def test_backfill_rejects_a_window_that_skips_observations(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            command = [sys.executable, str(ROOT / "data.py"), "--work-dir", directory]
            subprocess.run([*command, "ingest"], check=True, capture_output=True)
            subprocess.run(
                [*command, "transform", "--cutoff", "1"],
                check=True,
                capture_output=True,
            )
            before = {path.name: path.read_bytes() for path in work.iterdir()}
            result = subprocess.run(
                [*command, "backfill", "--start", "3", "--end", "3"],
                capture_output=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"skips observations", result.stderr)
            self.assertEqual(
                {path.name: path.read_bytes() for path in work.iterdir()}, before
            )
            complete = subprocess.run(
                [*command, "backfill", "--start", "2", "--end", "3"],
                capture_output=True,
            )
            self.assertEqual(complete.returncode, 0, complete.stderr)
            check = subprocess.run(
                [*command, "reconcile", "--cutoff", "3"], capture_output=True
            )
            self.assertEqual(check.returncode, 0, check.stderr)
