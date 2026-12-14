from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

import package_handbook
from package_handbook import extract_tracked, zip_payload


class HandbookPackagingTests(unittest.TestCase):
    def test_payload_has_stable_bytes_and_exact_manifest(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source"
            source.mkdir()
            (source / "README.md").write_bytes(b"# Handbook\n")
            files = [root / name for name in ("first.zip", "second.zip")]
            for path in files:
                zip_payload(source, path, "a" * 40, "bundle")
            self.assertEqual(files[0].read_bytes(), files[1].read_bytes())
            with ZipFile(files[0]) as payload:
                manifest = json.loads(payload.read("manifest.json"))
                self.assertEqual(manifest["commit"], "a" * 40)
                self.assertEqual(manifest["artifact"], "bundle")
                self.assertEqual(
                    manifest["files"],
                    {"README.md": sha256(payload.read("README.md")).hexdigest()},
                )

    def test_tracked_archive_rejects_links(self):
        with TemporaryDirectory() as directory:
            archive = BytesIO()
            with tarfile.open(fileobj=archive, mode="w") as output:
                entry = tarfile.TarInfo("examples/link")
                entry.type = tarfile.SYMTYPE
                entry.linkname = "../README.md"
                output.addfile(entry)
            with self.assertRaisesRegex(ValueError, "unsupported archive member"):
                extract_tracked(archive.getvalue(), Path(directory))

    def test_failed_build_can_retry_and_packages_only_the_commit(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            repo = root / "repo"
            repo.mkdir()
            output = root / "package"

            def git(*args):
                return subprocess.check_output(
                    ["git", "-C", str(repo), *args], stderr=subprocess.PIPE
                )

            def commit():
                git("add", "-A")
                git(
                    "-c",
                    "user.name=Handbook Test",
                    "-c",
                    "user.email=handbook@example.invalid",
                    "-c",
                    "commit.gpgsign=false",
                    "commit",
                    "-qm",
                    "Package fixture",
                )

            git("init", "-q")
            shutil.copy2(package_handbook.ROOT / "LICENSE.md", repo)
            shutil.copytree(package_handbook.ROOT / "LICENSES", repo / "LICENSES")
            for name in ("guide", "templates", "scripts", "examples"):
                (repo / name).mkdir()
            for name in (
                "AGENTS.md",
                "CLAUDE.md",
                "CONTRIBUTING.md",
                "requirements-docs.txt",
                "examples/case.txt",
                "templates/report.md",
            ):
                (repo / name).write_text("# Fixture\n", encoding="utf-8")
            (repo / "guide/coverage.md").write_text(
                "# Coverage\n\n| ID | Topic | Depth | Evidence | Review | Open gap |\n"
                "|---|---|---|---|---|---|\n"
                "| sample | [Sample](coverage.md) | Covered | — | Pending | None |\n",
                encoding="utf-8",
            )
            for name in ("build_site.py", "export_coverage.py", "package_handbook.py"):
                shutil.copy2(
                    package_handbook.ROOT / "scripts" / name, repo / "scripts" / name
                )
            readme = repo / "README.md"
            readme.write_text(
                "# Bad input\n\n[Missing](guide/missing.md)\n", encoding="utf-8"
            )
            commit()

            command = [
                sys.executable,
                str(repo / "scripts/package_handbook.py"),
                "--output",
                str(output),
            ]
            failed = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(failed.returncode, 0)
            self.assertIn("guide/missing.md", failed.stderr)
            self.assertFalse(output.exists())
            committed = "# Committed handbook\n"
            readme.write_text(committed, encoding="utf-8")
            makefile = (package_handbook.ROOT / "Makefile").read_bytes()
            (repo / "Makefile").write_bytes(makefile)
            commit()
            revision = git("rev-parse", "HEAD").decode().strip()
            readme.write_text("Uncommitted edit\n", encoding="utf-8")
            (repo / "examples/untracked.txt").write_text(
                "Untracked\n", encoding="utf-8"
            )
            retry = subprocess.run(
                [*command, "--ref", revision], capture_output=True, text=True
            )
            self.assertEqual(retry.returncode, 0, retry.stderr)

            with ZipFile(output / f"handbook-bundle-{revision[:12]}.zip") as bundle:
                self.assertEqual(bundle.read("README.md"), committed.encode())
                self.assertEqual(bundle.read("Makefile"), makefile)
                self.assertNotIn("examples/untracked.txt", bundle.namelist())
                with ZipFile(output / f"handbook-site-{revision[:12]}.zip") as site:
                    licenses = ["LICENSE.md"] + [
                        str(p.relative_to(repo))
                        for p in (repo / "LICENSES").rglob("*")
                        if p.is_file()
                    ]
                    for name in licenses:
                        self.assertEqual(site.read(name), (repo / name).read_bytes())
                        self.assertEqual(bundle.read(name), site.read(name))
                    self.assertIn("LICENSE/index.html", site.namelist())
