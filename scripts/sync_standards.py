"""Vendor a Hypertrial Standards release index into upstream/.

Usage: python3 scripts/sync_standards.py --tag vX.Y.Z --commit SHA [--root DIR] [--base-url URL]

Downloads <base-url>/<tag>/standards.json, checks it, then replaces
upstream/standards.json (the exact downloaded bytes) and upstream/standards.lock
(repository, tag, commit and sha256 of that file). Both files are written from
temporary files and replaced together. Stdlib only.
"""

from __future__ import annotations

import argparse
import http.client
import json
import os
import sys
import tempfile
import urllib.request
from collections.abc import Sequence
from pathlib import Path
from typing import BinaryIO, Final

from handbook_lib import (
    COMMIT_RE,
    REPOSITORY,
    TAG_RE,
    ManifestError,
    parse_index,
    sha256_hex,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_BASE_URL: Final = "https://github.com/hypertrial/standards/releases/download"
TIMEOUT_SECONDS: Final = 30
MAX_INDEX_BYTES: Final = 2 * 1024 * 1024
CHUNK_BYTES: Final = 64 * 1024


class SyncError(Exception):
    """The release index cannot be downloaded, checked or written."""


def sync(root: Path, tag: str, commit: str, base_url: str = DEFAULT_BASE_URL) -> None:
    if TAG_RE.fullmatch(tag) is None:
        raise SyncError("tag must look like vX.Y.Z")
    if COMMIT_RE.fullmatch(commit) is None:
        raise SyncError("commit must be 40 or 64 lowercase hex digits")
    url = f"{base_url.rstrip('/')}/{tag}/standards.json"
    data = _download(url)

    try:
        index = parse_index(data)
    except ManifestError as exc:
        raise SyncError(f"{url}: {exc}") from exc
    if index.version != tag.removeprefix("v"):
        raise SyncError(f"{url}: standards.json version {index.version} does not match tag {tag}")

    lock = {
        "repository": REPOSITORY,
        "tag": tag,
        "commit": commit,
        "sha256": sha256_hex(data),
    }
    lock_bytes = (json.dumps(lock, indent=2) + "\n").encode("utf-8")
    upstream = root / "upstream"
    upstream.mkdir(parents=True, exist_ok=True)
    _replace_together(upstream, [("standards.json", data), ("standards.lock", lock_bytes)])


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Vendor a standards release into upstream/.")
    parser.add_argument("--tag", required=True, help="release tag, such as v1.0.0")
    parser.add_argument(
        "--commit", required=True, help="full commit id the tag names (40 or 64 hex digits)"
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=REPO_ROOT,
        help="repository root to write (default: this repository)",
    )
    parser.add_argument(
        "--base-url",
        default=DEFAULT_BASE_URL,
        help="release download base URL; tests point this at a file:// directory",
    )
    args = parser.parse_args(argv)
    try:
        sync(args.root, args.tag, args.commit, args.base_url)
    except SyncError as exc:
        print(f"sync-standards: {exc}", file=sys.stderr)
        return 1
    print(f"synced upstream/ to {args.tag} at {args.commit}")
    return 0


def _download(url: str) -> bytes:
    try:
        with urllib.request.urlopen(url, timeout=TIMEOUT_SECONDS) as response:
            return _read_bounded(response)
    except (OSError, ValueError, http.client.HTTPException) as exc:
        raise SyncError(f"cannot download {url}: {exc}") from exc


def _read_bounded(response: BinaryIO) -> bytes:
    chunks: list[bytes] = []
    total = 0
    while True:
        chunk = response.read(CHUNK_BYTES)
        if not chunk:
            break
        total += len(chunk)
        if total > MAX_INDEX_BYTES:
            raise SyncError(f"standards.json is larger than {MAX_INDEX_BYTES} bytes")
        chunks.append(chunk)
    return b"".join(chunks)


def _replace_together(directory: Path, files: Sequence[tuple[str, bytes]]) -> None:
    """Write every file to a temporary file first, then replace the targets."""
    staged: list[tuple[Path, Path]] = []
    try:
        for name, data in files:
            handle, temp_name = tempfile.mkstemp(dir=directory, prefix=f".{name}.", suffix=".tmp")
            temp = Path(temp_name)
            staged.append((temp, directory / name))
            with os.fdopen(handle, "wb") as stream:
                stream.write(data)
            os.chmod(temp, 0o644)
        for temp, final in staged:
            os.replace(temp, final)
    except OSError as exc:
        for temp, _ in staged:
            temp.unlink(missing_ok=True)
        raise SyncError(f"cannot write {directory}: {exc}") from exc


if __name__ == "__main__":
    raise SystemExit(main())
