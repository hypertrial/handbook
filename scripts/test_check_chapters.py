from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest

from check_chapters import ROOT, check_catalogue, check_fingerprints
from check_examples import REFERENCE_CASES


class ChapterCatalogueTests(unittest.TestCase):
    def test_current_catalogue_has_all_required_routes(self):
        self.assertEqual(check_catalogue(ROOT), [])

    def test_missing_chapter_navigation_and_duplicate_requirement_are_detected(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            for directory in ("guide", "examples"):
                shutil.copytree(
                    ROOT / directory,
                    root / directory,
                    ignore=shutil.ignore_patterns("__pycache__"),
                )
            index = root / "guide/index.md"
            content = index.read_text(encoding="utf-8").splitlines()
            index.write_text(
                "\n".join(line for line in content if not line.startswith("- [01 · "))
                + "\n"
            )
            chapter = next((root / "guide/chapters").glob("02-*.md"))
            chapter.write_text(chapter.read_text().replace("CH02-R02", "CH02-R01"))
            (root / "examples" / REFERENCE_CASES[0] / "README.md").unlink()
            (root / "guide/make-v0.1.0.md").write_text("Changed contract")
            errors = check_catalogue(root)
            self.assertIn(
                "Missing or changed Make standard snapshot: guide/make-v0.1.0.md",
                errors,
            )
            self.assertIn("Chapter catalogue must list 01 through 58 in order", errors)
            self.assertIn("Duplicate requirement ID CH02-R01", errors)
            self.assertIn(
                f"Missing reference case artifact: {REFERENCE_CASES[0]}/README.md",
                errors,
            )

    def test_stale_evidence_fingerprint_is_detected(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "case.py").write_text("VALUE = 2\n", encoding="utf-8")
            (root / "report.md").write_text(f"- `case.py`: `{'0' * 64}`\n")
            self.assertEqual(
                check_fingerprints(root),
                [f"Stale evidence fingerprint: {root.name}/case.py"],
            )
