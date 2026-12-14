from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import build_site


class SiteBuildChecks(unittest.TestCase):
    def test_clean_preserves_unowned_output_and_adjacent_data(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            directory = root / ".handbook-build"
            directory.mkdir()
            sentinel = directory / "notes.txt"
            sentinel.write_text("User data")
            with self.assertRaisesRegex(ValueError, "not owned"):
                build_site.clean_managed_site(directory)
            self.assertEqual(sentinel.read_text(), "User data")

            (directory / ".owner").write_text(build_site.BUILD_MARKER)
            site = directory / "site"
            site.mkdir()
            (site / "index.html").write_text("Generated output")
            build_site.clean_managed_site(directory)
            build_site.clean_managed_site(directory)
            self.assertFalse(site.exists())
            self.assertEqual(sentinel.read_text(), "User data")

    def test_failed_build_leaves_output_available_for_retry(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for folder in ("guide", "templates", "examples", "scripts"):
                (root / folder).mkdir()
            for name in ("AGENTS.md", "CONTRIBUTING.md"):
                (root / name).write_text("# Handbook\n")
            shutil.copy2(build_site.ROOT / "LICENSE.md", root)
            shutil.copytree(build_site.ROOT / "LICENSES", root / "LICENSES")
            (root / "README.md").write_text(
                "# Handbook\n\n[Missing](guide/missing.md)\n"
            )
            script = root / "scripts/build_site.py"
            shutil.copy2(build_site.__file__, script)
            output = root / "output"
            command = [sys.executable, str(script), "--output", str(output)]

            failed = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(failed.returncode, 0)
            self.assertIn("guide/missing.md", failed.stderr)
            self.assertFalse(output.exists())

            (root / "guide/missing.md").write_text("# The missing chapter\n")
            (root / "examples/form.html").write_text("<title>Example form</title>")
            (root / "examples/Queue.lean").write_text("#check Nat\n")
            (root / "examples/herd-switch.export").write_text('opam-version: "2.0"\n')
            (root / "examples/model.sql").write_text("SELECT 1\n")
            (root / "examples/profiles.yml").write_text("profile: example\n")
            (root / "examples/Makefile").write_text("data:\n\t@true\n")
            (root / "examples/local-browser.bin").write_bytes(b"local dependency")
            artifacts = root / "examples/artifacts"
            artifacts.mkdir()
            (artifacts / "run.json").write_text("{}")
            retry = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(retry.returncode, 0, retry.stderr)
            self.assertTrue((output / "guide/missing/index.html").is_file())
            self.assertTrue((output / "examples/form.html").is_file())
            self.assertTrue((output / "examples/Queue.lean").is_file())
            self.assertTrue((output / "examples/herd-switch.export").is_file())
            self.assertTrue((output / "examples/model.sql").is_file())
            self.assertTrue((output / "examples/profiles.yml").is_file())
            self.assertTrue((output / "examples/Makefile").is_file())
            self.assertTrue((output / "LICENSE/index.html").is_file())
            licenses = ["LICENSE.md"] + [
                str(p.relative_to(root))
                for p in (root / "LICENSES").rglob("*")
                if p.is_file()
            ]
            for name in licenses:
                self.assertEqual(
                    (root / name).read_bytes(), (output / name).read_bytes()
                )
            self.assertFalse((output / "examples/local-browser.bin").exists())
            self.assertFalse((output / "examples/artifacts/run.json").exists())


if __name__ == "__main__":
    unittest.main()
