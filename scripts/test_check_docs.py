from pathlib import Path
import shutil
import tempfile
import unittest

from check_docs import ROOT, check, check_links


class DocumentationChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve() / "handbook"
        (self.root / "guide").mkdir(parents=True)
        (self.root / "README.md").write_text(
            "[chapter](guide/chapter.md#valid-heading)"
        )
        (self.root / "AGENTS.md").write_text("# Agents")
        (self.root / "CONTRIBUTING.md").write_text("# Contributing")
        (self.root / "guide/index.md").write_text("[Chapter](chapter.md)")
        (self.root / "guide/chapter.md").write_text("# Valid heading")

    def test_valid_links(self):
        self.assertEqual(check(self.root), [])

    def test_missing_target_is_reported(self):
        (self.root / "README.md").write_text("[missing](guide/missing.md)")
        self.assertTrue(any("missing guide/missing.md" in e for e in check(self.root)))

    def test_stale_anchor_is_reported(self):
        (self.root / "README.md").write_text("[stale](guide/chapter.md#stale)")
        self.assertTrue(any("missing anchor" in e for e in check(self.root)))

    def test_unindexed_chapter_is_reported(self):
        (self.root / "guide/extra.md").write_text("# Extra")
        self.assertTrue(any("missing chapter" in e for e in check(self.root)))

    def test_heading_collision_uses_unique_suffix(self):
        (self.root / "guide/chapter.md").write_text("# Topic\n## Topic\n## Topic-1\n")
        (self.root / "README.md").write_text(
            "[third heading](guide/chapter.md#topic-1-1)"
        )
        self.assertEqual(check(self.root), [])

    def test_existing_target_outside_handbook_is_rejected(self):
        (self.root.parent / "outside.md").write_text("# Outside")
        (self.root / "README.md").write_text("[outside](../outside.md)")
        self.assertEqual(
            check(self.root), ["README.md: link leaves handbook ../outside.md"]
        )

    def test_documented_installation_bundle_is_self_contained(self):
        for name in ("fresh-project", "existing-project/docs/verification"):
            with self.subTest(layout=name):
                bundle = self.root / name
                bundle.mkdir(parents=True)
                shutil.copy2(ROOT / "AGENTS.md", bundle / "AGENTS.md")
                shutil.copy2(ROOT / "LICENSE.md", bundle / "LICENSE.md")
                for folder in ("LICENSES", "guide", "templates", "examples"):
                    shutil.copytree(
                        ROOT / folder,
                        bundle / folder,
                        ignore=shutil.ignore_patterns("__pycache__"),
                    )
                self.assertEqual(check_links(bundle, sorted(bundle.rglob("*.md"))), [])


if __name__ == "__main__":
    unittest.main()
