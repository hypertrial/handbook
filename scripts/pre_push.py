"""Check the exact commits sent by Git and retain verified packages for releases."""

import argparse
from collections.abc import Iterable
from dataclasses import dataclass, field
import os
from pathlib import Path
import re
import shlex
import shutil
import stat
import subprocess
import sys
from tempfile import TemporaryDirectory

from affected_labs import TRACKS, changed_paths, select_labs
from build_site import managed_workspace


OBJECT_ID = re.compile(r"[a-f0-9]{40}|[a-f0-9]{64}")
LAB_PYTHON = {
    "lakehouse-compaction": 12,
    "sql-optimizer-rewrite": 12,
    "incremental-dbt": 12,
}


@dataclass
class PushChecks:
    release: bool = False
    labs: set[str] = field(default_factory=set)


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], text=True).strip()


def commit_id(ref: str) -> str:
    return git("rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}")


def plan_updates(lines: Iterable[str]) -> dict[str, PushChecks]:
    updates: dict[str, PushChecks] = {}
    for line in lines:
        fields = line.split()
        if len(fields) != 4:
            raise ValueError("expected four fields in a Git pre-push ref update")
        _, local_oid, remote_ref, remote_oid = fields
        if not OBJECT_ID.fullmatch(local_oid) or not OBJECT_ID.fullmatch(remote_oid):
            raise ValueError("pre-push received an invalid Git object ID")
        if not local_oid.strip("0") or not remote_ref.startswith(
            ("refs/heads/", "refs/tags/")
        ):
            continue
        revision = commit_id(local_oid)
        checks = updates.setdefault(revision, PushChecks())
        if remote_ref == "refs/heads/main" or remote_ref.startswith("refs/tags/"):
            checks.release = True
        if remote_ref.startswith("refs/tags/"):
            checks.labs.update(TRACKS)
        else:
            checks.labs.update(select_labs(changed_paths(remote_oid, revision)))
    return updates


def install_hook(root: Path) -> None:
    source = root / ".githooks/pre-push"
    target = Path(
        git("rev-parse", "--path-format=absolute", "--git-path", "hooks/pre-push")
    )
    common = Path(
        git("rev-parse", "--path-format=absolute", "--git-common-dir")
    ).resolve()
    if target.is_symlink() or (
        target.resolve() != source.resolve()
        and not target.parent.resolve().is_relative_to(common)
    ):
        raise ValueError(f"pre-push is managed outside this repository: {target}")
    hook = source.read_bytes()
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        with TemporaryDirectory(
            prefix="install-pre-push-", dir=target.parent
        ) as staging:
            staged_hook = Path(staging) / "pre-push"
            staged_hook.write_bytes(hook)
            staged_hook.chmod(staged_hook.stat().st_mode | stat.S_IXUSR)
            try:
                os.link(staged_hook, target)
            except FileExistsError:
                pass
    if target.is_symlink() or not target.is_file() or target.read_bytes() != hook:
        raise ValueError(
            f"an existing pre-push hook owns {target}; integrate {source} there"
        )
    if not target.stat().st_mode & stat.S_IXUSR:
        target.chmod(target.stat().st_mode | stat.S_IXUSR)
    print(f"Installed pre-push hook at {target}")


def python_for(minor: int) -> str:
    variable = f"HANDBOOK_PYTHON_3{minor}"
    configured = os.getenv(variable)
    if not configured:
        config = subprocess.run(
            ["git", "config", "--local", "--get", f"handbook.python3{minor}"],
            text=True,
            capture_output=True,
            check=False,
        )
        if config.returncode not in (0, 1):
            raise ValueError(config.stderr.strip())
        configured = config.stdout.strip()
    executable = shutil.which(configured or f"python3.{minor}")
    if not executable:
        raise ValueError(
            f"CPython 3.{minor} is required; set {variable} to its executable"
        )
    result = subprocess.check_output(
        [
            executable,
            "-E",
            "-c",
            "import sys; print(sys.implementation.name, *sys.version_info[:2])",
        ],
        text=True,
    ).strip()
    if result != f"cpython 3 {minor}":
        raise ValueError(
            f"{executable} reported {result}; CPython 3.{minor} is required"
        )
    return os.path.abspath(executable)


def run(command: list[str], cwd: Path, env: dict[str, str]) -> None:
    subprocess.run(command, cwd=cwd, env=env, check=True)


def check_release_package(
    root: Path,
    checkout: Path,
    package: Path,
    revision: str,
    env: dict[str, str],
    retain: bool,
) -> None:
    python = str(checkout / ".venv/bin/python")
    run(
        [
            python,
            "scripts/package_handbook.py",
            "--ref",
            revision,
            "--output",
            str(package),
        ],
        checkout,
        env,
    )
    readback = [python, "scripts/check_package.py", str(package), "--commit", revision]
    run(readback, checkout, env)
    if retain:
        managed = root / ".handbook-build"
        managed_workspace(managed, create=True)
        parent = managed / "packages"
        saved = parent / revision
        if parent.is_symlink() or saved.is_symlink():
            raise ValueError(f"unexpected release package path: {saved}")
        parent.mkdir(exist_ok=True)
        if not saved.exists():
            with TemporaryDirectory(prefix="package-", dir=parent) as staging:
                staging_package = Path(staging) / "verified"
                shutil.copytree(package, staging_package)
                try:
                    staging_package.rename(saved)
                except OSError:
                    if not saved.is_dir():
                        raise
        run(
            [python, "scripts/check_package.py", str(saved), "--commit", revision],
            checkout,
            env,
        )
        print(f"Verified release packages retained at {saved}", flush=True)


def check_revision(
    root: Path, revision: str, checks: PushChecks, interpreters: dict[int, str]
) -> None:
    labs = [lab for lab in TRACKS if lab in checks.labs]
    print(
        f"Pre-push {revision}, specialist labs: {', '.join(labs) or 'none affected'}",
        flush=True,
    )
    local_variables = set(git("rev-parse", "--local-env-vars").splitlines())
    local_variables.update(
        (
            "MAKEFLAGS",
            "MAKEOVERRIDES",
            "MAKELEVEL",
            "MFLAGS",
            "GNUMAKEFLAGS",
            "PYTHONHOME",
            "PYTHONPATH",
        )
    )
    env = {
        key: value for key, value in os.environ.items() if key not in local_variables
    }
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    with TemporaryDirectory(prefix="handbook-pre-push-") as directory:
        stage = Path(directory)
        checkouts: dict[int, Path] = {}
        for minor, python in interpreters.items():
            checkout = stage / f"python3-{minor}"
            run(
                [
                    "git",
                    "clone",
                    "--quiet",
                    "--shared",
                    "--no-checkout",
                    "--",
                    str(root),
                    str(checkout),
                ],
                stage,
                env,
            )
            run(
                [
                    "git",
                    "-c",
                    "core.hooksPath=/dev/null",
                    "-c",
                    "core.autocrlf=false",
                    "checkout",
                    "--quiet",
                    "--detach",
                    revision,
                ],
                checkout,
                env,
            )
            run(["make", "setup", f"PYTHON={shlex.quote(python)}"], checkout, env)
            run(["make", "ci", "CI_VERIFY_SCOPE=portable"], checkout, env)
            checkouts[minor] = checkout
        release_checkout = checkouts[13]
        if checks.release:
            run(
                [".venv/bin/python", "scripts/check_chapters.py", "--require-review"],
                release_checkout,
                env,
            )
        for lab in labs:
            run(
                ["make", "verify", "VERIFY_SCOPE=lab", f"LAB={lab}"],
                checkouts[LAB_PYTHON.get(lab, 13)],
                env,
            )
        check_release_package(
            root, release_checkout, stage / "package", revision, env, checks.release
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--install", action="store_true", help="install this checkout's hook"
    )
    mode.add_argument(
        "--ref", help="manually run the full gate for a committed revision"
    )
    parser.add_argument("remote", nargs="?")
    parser.add_argument("url", nargs="?")
    args = parser.parse_args()
    try:
        root = Path(git("rev-parse", "--show-toplevel"))
        if args.install:
            install_hook(root)
            return 0
        if args.ref:
            updates = {commit_id(args.ref): PushChecks(release=True, labs=set(TRACKS))}
        else:
            if args.remote is None or args.url is None:
                parser.error(
                    "expected --install, --ref or the remote name and URL from Git"
                )
            updates = plan_updates(sys.stdin)
        if updates:
            interpreters = {minor: python_for(minor) for minor in (12, 13)}
            for revision, checks in updates.items():
                check_revision(root, revision, checks, interpreters)
        else:
            print("Pre-push: no outgoing branch or tag commits")
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"Pre-push failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
