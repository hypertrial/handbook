"""Build site and portable ZIP artifacts from one committed handbook tree."""

import argparse
from hashlib import sha256
import io
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parent.parent
INPUTS = (
    "README.md",
    "AGENTS.md",
    "CLAUDE.md",
    "CONTRIBUTING.md",
    "LICENSE.md",
    "LICENSES",
    "requirements-docs.txt",
    "guide",
    "templates",
    "examples",
    "scripts",
)


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def extract_tracked(archive, destination):
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as source:
        for member in source:
            if not (member.isfile() or member.isdir()):
                raise ValueError(f"unsupported archive member: {member.name}")
            source.extract(member, destination, filter="data")


def digest(data):
    return sha256(data).hexdigest()


def zip_payload(source, destination, revision, kind):
    files = sorted(path for path in source.rglob("*") if path.is_file())
    manifest = {"schema_version": 1, "commit": revision, "artifact": kind, "files": {}}
    with ZipFile(destination, "w") as output:

        def write(name, data, executable=False):
            entry = ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = (
                stat.S_IFREG | (0o755 if executable else 0o644)
            ) << 16
            output.writestr(entry, data, compress_type=ZIP_DEFLATED, compresslevel=9)

        for path in files:
            name = path.relative_to(source).as_posix()
            if path.is_symlink() or name == "manifest.json":
                raise ValueError(f"reserved or unsupported file: {name}")
            data = path.read_bytes()
            manifest["files"][name] = digest(data)
            write(name, data, executable=bool(path.stat().st_mode & stat.S_IXUSR))
        write("manifest.json", (json.dumps(manifest, indent=2) + "\n").encode())


def build(output, ref):
    revision = (
        git("rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}")
        .decode()
        .strip()
    )
    epoch = git("show", "-s", "--format=%ct", revision).decode().strip()
    optional = ("Makefile", "requirements-dev.txt", "mypy.ini", ".githooks")
    included = (
        git("ls-tree", "--name-only", revision, "--", *optional).decode().splitlines()
    )
    inputs = (*INPUTS, *included)
    output = output.resolve()
    if output.exists():
        raise ValueError(f"output already exists: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)

    with TemporaryDirectory(prefix="handbook-package-", dir=output.parent) as temporary:
        stage = Path(temporary)
        bundle = stage / "bundle"
        site = stage / "site"
        archives = stage / "archives"
        bundle.mkdir()
        extract_tracked(git("archive", "--format=tar", revision, "--", *inputs), bundle)
        environment = {
            **os.environ,
            "SOURCE_DATE_EPOCH": epoch,
            "PYTHONDONTWRITEBYTECODE": "1",
        }
        coverage = subprocess.check_output(
            [sys.executable, str(bundle / "scripts/export_coverage.py")],
            env=environment,
        )
        subprocess.run(
            [
                sys.executable,
                str(bundle / "scripts/build_site.py"),
                "--output",
                str(site),
            ],
            env=environment,
            check=True,
        )
        (bundle / "coverage.json").write_bytes(coverage)
        (site / "coverage.json").write_bytes(coverage)
        archives.mkdir()
        names = [f"handbook-{kind}-{revision[:12]}.zip" for kind in ("site", "bundle")]
        for source, name, kind in zip((site, bundle), names, ("site", "bundle")):
            zip_payload(source, archives / name, revision, kind)
        checksums = [
            f"{digest((archives / name).read_bytes())}  {name}\n" for name in names
        ]
        (archives / "SHA256SUMS").write_text("".join(checksums), encoding="utf-8")
        if output.exists():
            raise ValueError(f"output already exists: {output}")
        archives.rename(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="HEAD", help="committed revision to package")
    parser.add_argument(
        "--output", type=Path, required=True, help="fresh output directory"
    )
    args = parser.parse_args()
    build(args.output, args.ref)


if __name__ == "__main__":
    main()
