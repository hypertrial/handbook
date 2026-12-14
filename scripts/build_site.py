"""Stage the Markdown handbook and build a local MkDocs preview."""

import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE_ASSETS = {
    ".md",
    ".py",
    ".sh",
    ".json",
    ".csv",
    ".txt",
    ".litmus",
    ".html",
    ".css",
    ".js",
    ".lean",
    ".export",
    ".sql",
    ".yml",
    ".yaml",
    ".java",
    ".xml",
    ".toml",
}
BUILD_DIR = ROOT / ".handbook-build"
BUILD_MARKER = "Assurance Engineering Handbook managed build\n"


def omit_example_assets(directory, names):
    ignored = []
    for name in names:
        path = Path(directory) / name
        if name.startswith(".") or name in {"__pycache__", "node_modules", "artifacts"}:
            ignored.append(name)
        elif path.is_symlink() or (
            path.is_file() and name != "Makefile" and path.suffix not in EXAMPLE_ASSETS
        ):
            ignored.append(name)
    return ignored


def build_site(output: Path) -> None:
    if output.exists():
        raise ValueError(f"output already exists: {output}")
    with tempfile.TemporaryDirectory(prefix="assurance-site-") as temporary:
        stage = Path(temporary)
        docs = stage / "docs"
        docs.mkdir()
        for filename in ("AGENTS.md", "CONTRIBUTING.md", "LICENSE.md"):
            shutil.copy2(ROOT / filename, docs / filename)
        shutil.copytree(ROOT / "LICENSES", docs / "LICENSES")
        shutil.copytree(ROOT / "guide", docs / "guide")
        shutil.copytree(
            ROOT / "examples", docs / "examples", ignore=omit_example_assets
        )
        # MkDocs reserves templates/ for theme overrides. Rewrite only staged links.
        shutil.copytree(ROOT / "templates", docs / "report-templates")
        shutil.copy2(ROOT / "README.md", docs / "index.md")
        for page in docs.rglob("*.md"):
            content = page.read_text(encoding="utf-8")
            content = re.sub(
                r"(?<=\()(<?(?:\.\.?/)*)templates/", r"\1report-templates/", content
            )
            page.write_text(content, encoding="utf-8")
        (stage / "mkdocs.yml").write_text(
            "site_name: Assurance Engineering Handbook\n"
            "docs_dir: docs\n"
            "theme: mkdocs\n"
            "plugins:\n  - search\n"
            "validation:\n  links:\n    anchors: warn\n"
            "    absolute_links: warn\n    unrecognized_links: warn\n"
        )
        built_site = stage / "site"
        subprocess.run(
            [
                sys.executable,
                "-m",
                "mkdocs",
                "build",
                "--strict",
                "-f",
                str(stage / "mkdocs.yml"),
                "-d",
                str(built_site),
            ],
            check=True,
        )
        # Preserve the same copyable license map in site and portable archives.
        shutil.copy2(ROOT / "LICENSE.md", built_site / "LICENSE.md")
        # Leave the requested path untouched if MkDocs rejects the staged site.
        shutil.copytree(built_site, output)


def managed_workspace(directory: Path, *, create: bool) -> bool:
    marker = directory / ".owner"
    if directory.is_symlink():
        raise ValueError(f"managed build path is a symlink: {directory}")
    if not directory.exists():
        if not create:
            return False
        directory.mkdir()
        marker.write_text(BUILD_MARKER, encoding="utf-8")
    if (
        marker.is_symlink()
        or not marker.is_file()
        or marker.read_text(encoding="utf-8") != BUILD_MARKER
    ):
        raise ValueError(f"build directory is not owned by the handbook: {directory}")
    return True


def clean_managed_site(directory: Path) -> None:
    if managed_workspace(directory, create=False):
        site = directory / "site"
        if site.is_symlink() or (site.exists() and not site.is_dir()):
            raise ValueError(f"unexpected managed site path: {site}")
        if site.exists():
            shutil.rmtree(site)


def build_managed_site(directory: Path) -> None:
    managed_workspace(directory, create=True)
    with tempfile.TemporaryDirectory(prefix="build-", dir=directory) as temporary:
        staged = Path(temporary) / "site"
        build_site(staged)
        clean_managed_site(directory)
        staged.rename(directory / "site")


def main() -> None:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--managed", action="store_true")
    mode.add_argument("--clean-managed", action="store_true")
    args = parser.parse_args()
    try:
        if args.managed:
            build_managed_site(BUILD_DIR)
        elif args.clean_managed:
            clean_managed_site(BUILD_DIR)
        else:
            build_site(args.output.resolve())
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
