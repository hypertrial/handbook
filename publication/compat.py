"""Prepare the old GitHub Pages address without changing its JSON feed."""

import hashlib
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RELEASE = ROOT / "publication/releases/v1.0.0/terms.json"
DIGEST = "4ec649984aa6ad1745d6ae4f9a8f5a4d270818bd03feeee21496fb4c9d79fa8e"
OUT = ROOT / "dist/compat"


def main():
    data = RELEASE.read_bytes()
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError("Handbook release checksum mismatch")
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    (OUT / "terms.json").write_bytes(data)
    (OUT / ".nojekyll").touch()
    (OUT / "index.html").write_text('''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Hypertrial Handbook Has Moved</title></head>
<body><main><h1>Hypertrial Handbook Has Moved</h1><p>Visit <a href="https://handbook.hypertrial.ai/">handbook.hypertrial.ai</a> for the current glossary.</p></main>
<script src="redirect.js"></script></body></html>''', encoding="utf-8")
    (OUT / "redirect.js").write_text(
        'window.location.replace("https://handbook.hypertrial.ai/" + window.location.search + window.location.hash);\n',
        encoding="utf-8",
    )
    print(f"Built compatibility output in {OUT}")


if __name__ == "__main__":
    main()
