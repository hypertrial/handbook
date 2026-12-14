from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from export_coverage import ROOT, export_coverage


class CoverageExportTests(unittest.TestCase):
    def test_current_catalog_has_stable_local_routes(self):
        catalog = export_coverage(ROOT / "guide" / "coverage.md", ROOT)
        self.assertEqual(catalog["schema_version"], 1)
        topics = {row["id"]: row for row in catalog["topics"]}
        self.assertEqual(
            topics["data-assurance"]["page"], "guide/tracks/data-assurance.md"
        )
        self.assertIn(
            "examples/data-assurance/report.md", topics["data-assurance"]["evidence"]
        )

    def test_rejects_duplicate_id_and_external_route(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            page = root / "coverage.md"
            header = "| ID | Topic | Depth | Evidence | Review | Open gap |\n|---|---|---|---|---|---|\n"
            local = (
                "| sample | [Topic](coverage.md) | Covered | — | Pending | No runs |\n"
            )
            page.write_text(header + local + local, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "invalid coverage row: sample"):
                export_coverage(page, root)
            page.write_text(
                header + local.replace("coverage.md", "https://example.com"),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "link must refer to the handbook"):
                export_coverage(page, root)
