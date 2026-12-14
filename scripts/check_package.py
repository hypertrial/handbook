"""Read back release ZIPs and replay the migration case from both bundle layouts."""

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile


MIGRATION = "examples/queue-migration-release"
DECISIONS = ["proceed", "hold", "block_rollback"]
LICENSE_FILES = (
    "LICENSE.md",
    "LICENSES/CC-BY-4.0.txt",
    "LICENSES/MIT.txt",
    "LICENSES/third-party/bootstrap.txt",
    "LICENSES/third-party/bootswatch.txt",
    "LICENSES/third-party/font-awesome.txt",
    "LICENSES/third-party/lunr.txt",
    "LICENSES/third-party/mkdocs.txt",
    "LICENSES/third-party/popper.txt",
)


def read_archive(archive: ZipFile, commit: str, kind: str) -> None:
    manifest = json.loads(archive.read("manifest.json"))
    if (manifest["schema_version"], manifest["commit"], manifest["artifact"]) != (
        1,
        commit,
        kind,
    ):
        raise ValueError(f"{kind}: manifest identity does not match {commit}")
    members = archive.infolist()
    names = {member.filename for member in members}
    if len(members) != len(names) or names != {"manifest.json", *manifest["files"]}:
        raise ValueError(f"{kind}: manifest membership does not match ZIP entries")
    for member in members:
        name = member.filename
        path = PurePosixPath(name)
        if (
            path.is_absolute()
            or ".." in path.parts
            or not stat.S_ISREG(member.external_attr >> 16)
        ):
            raise ValueError(f"{kind}: invalid archive file {name}")
        if (
            name != "manifest.json"
            and sha256(archive.read(member)).hexdigest() != manifest["files"][name]
        ):
            raise ValueError(f"{kind}: manifest checksum mismatch for {name}")
    print(
        f"{kind}: matched {len(members) - 1} payload files and commit {commit}",
        flush=True,
    )


def replay(bundle: Path) -> None:
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    result = subprocess.check_output(
        [sys.executable, f"{MIGRATION}/decision.py"], cwd=bundle, env=env
    )
    decisions = [row["decision"] for row in json.loads(result)]
    if decisions != DECISIONS:
        raise ValueError(f"{bundle}: expected {DECISIONS}, got {decisions}")
    subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", MIGRATION, "-v"],
        cwd=bundle,
        check=True,
        env=env,
        timeout=120,
    )
    print(f"{bundle.name}: {', '.join(decisions)}", flush=True)


def check_package(directory: Path, commit: str) -> None:
    site_name, bundle_name = [
        f"handbook-{kind}-{commit[:12]}.zip" for kind in ("site", "bundle")
    ]
    checksums = "".join(
        f"{sha256((directory / name).read_bytes()).hexdigest()}  {name}\n"
        for name in (site_name, bundle_name)
    )
    if (directory / "SHA256SUMS").read_text(encoding="utf-8") != checksums:
        raise ValueError("ZIP checksums do not match SHA256SUMS")
    with (
        ZipFile(directory / site_name) as site,
        ZipFile(directory / bundle_name) as bundle,
        TemporaryDirectory(prefix="handbook-readback-") as temporary,
    ):
        read_archive(site, commit, "site")
        read_archive(bundle, commit, "bundle")
        for name in LICENSE_FILES:
            if site.read(name) != bundle.read(name):
                raise ValueError(f"Site and bundle license file differs: {name}")
        coverage_bytes = site.read("coverage.json")
        if coverage_bytes != bundle.read("coverage.json"):
            raise ValueError("Site and bundle coverage exports differ")
        coverage = json.loads(coverage_bytes)
        chapters = [
            row
            for row in coverage["topics"]
            if re.fullmatch(r"chapter-\d{2}", row["id"])
        ]
        if coverage["schema_version"] != 1 or len(chapters) != 58:
            raise ValueError("Expected coverage schema v1 with 58 chapters")
        register_path = "guide/requirements.json"
        register_bytes = site.read(register_path)
        if register_bytes != bundle.read(register_path):
            raise ValueError("Site and bundle requirement registers differ")
        register = json.loads(register_bytes)
        if register["schema_version"] != 1 or "DATA-INCR-001" not in {
            item["id"] for item in register["requirements"]
        }:
            raise ValueError(
                "Expected the versioned requirement register to include DATA-INCR-001"
            )
        routes = {
            entry["location"].split("#", 1)[0]
            for entry in json.loads(site.read("search/search_index.json"))["docs"]
        }
        for row in chapters:
            page = row["page"].removesuffix(".md")
            if row["page"] not in bundle.namelist() or page + "/" not in routes:
                raise ValueError(f"Chapter missing from bundle or search index: {page}")
            site.getinfo(page + "/index.html")
        for page in (
            "index.html",
            "LICENSE/index.html",
            "guide/index.html",
            "guide/adoption/index.html",
            "report-templates/assurance-case/index.html",
            "report-templates/assurance-report/index.html",
        ):
            site.getinfo(page)
        for name in (
            "Makefile",
            "requirements-dev.txt",
            "mypy.ini",
            "scripts/verify.py",
        ):
            bundle.getinfo(name)
        root = Path(temporary) / "standalone"
        bundle.extractall(root)
        help_text = subprocess.check_output(["make", "help"], cwd=root, text=True)
        if "format-check" not in help_text or "CI_VERIFY_SCOPE" not in help_text:
            raise ValueError("Standalone bundle is missing the core Make interface")
        replay(root)
        nested = Path(temporary) / "host" / "docs" / "verification"
        nested.mkdir(parents=True)
        shutil.copy2(root / "AGENTS.md", nested)
        shutil.copy2(root / "LICENSE.md", nested)
        for name in ("LICENSES", "guide", "templates", "examples"):
            shutil.copytree(root / name, nested / name)
        for name in LICENSE_FILES:
            if (root / name).read_bytes() != (nested / name).read_bytes():
                raise ValueError(f"Nested installation license differs: {name}")
        replay(nested)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    parser.add_argument("--commit", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", args.commit):
        parser.error("--commit must be a full hexadecimal Git commit ID")
    try:
        check_package(args.package, args.commit)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        print(f"Package readback failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
