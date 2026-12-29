"""Verify one standalone copy, or update/check siblings from Standards."""

import argparse
import hashlib
import json
from pathlib import Path
from shutil import copyfile

HERE = Path(__file__).resolve().parent
SKIP = {"node_modules", "__pycache__", ".DS_Store", "test-results", "playwright-report"}


def files(directory: Path) -> dict[str, str]:
    shared = directory / "shared"
    return {
        path.relative_to(shared).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in shared.rglob("*")
        if not SKIP.intersection(path.relative_to(shared).parts) and path.is_file()
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sync", action="store_true")
    parser.add_argument("repos", type=Path, nargs="*")
    args = parser.parse_args()
    pin = HERE / "shared-lock.json"
    if args.sync:
        if HERE.parent.name != "standards":
            parser.error("Sync from the standards repository")
        # Content revision remains stable across commits and standalone archives.
        manifest = json.dumps(files(HERE), indent=2, sort_keys=True) + "\n"
        pin.write_text(manifest)
    expected = json.loads(pin.read_text())
    for directory in [HERE, *((repo / "publication").resolve() for repo in args.repos)]:
        if args.sync and directory != HERE:
            if not (directory / "shared").is_dir():
                parser.error(f"Missing shared directory in {directory}")
            for name in expected:
                target = directory / "shared" / name
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(HERE / "shared" / name, target)
            for name in ("sync_shared.py", pin.name):
                copyfile(HERE / name, directory / name)
        actual = files(directory)
        changed = sorted(
            k for k in expected.keys() | actual.keys() if expected.get(k) != actual.get(k)
        )
        if changed or (directory / pin.name).read_bytes() != pin.read_bytes():
            raise SystemExit(f"Shared files differ in {directory}: {changed or [pin.name]}")
        print(f"{directory}: {len(actual)} shared files match")


if __name__ == "__main__":
    main()
