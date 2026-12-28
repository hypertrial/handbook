"""Build the public Handbook from the selected, immutable release data."""

from __future__ import annotations

import hashlib
import html
import json
import shutil
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build import render_example, render_inline  # noqa: E402
from heading_names import HEADING_NAMES, STANDARD_NAMES  # noqa: E402
from shared.layout import copy_assets, hero, page, version_link  # noqa: E402

VERSION = "v1.0.0"
COMMIT = "26e571c7cef0604c3a7c727878901cd51806e7a5"
DIGEST = "4ec649984aa6ad1745d6ae4f9a8f5a4d270818bd03feeee21496fb4c9d79fa8e"
RELEASE = ROOT / "publication" / "releases" / VERSION / "terms.json"
# Add approved editions here. The selected edition also appears at the root.
RELEASES = {
    "v1.0.0": {
        "commit": COMMIT,
        "sha256": DIGEST,
        "counts": {"assurance": 82, "data": 43, "standards": 93},
    },
}
OUT = ROOT / "dist" / "site"


def approved_data(version: str = VERSION) -> tuple[bytes, dict]:
    manifest = RELEASES[version]
    release = RELEASE if version == VERSION else ROOT / "publication" / "releases" / version / "terms.json"
    data = release.read_bytes()
    if hashlib.sha256(data).hexdigest() != manifest["sha256"]:
        raise ValueError(f"{release} does not match the approved release checksum")
    document = json.loads(data)
    terms = document["terms"]
    if document["version"] != version.removeprefix("v") or len(terms) != sum(manifest["counts"].values()):
        raise ValueError("unexpected Handbook release version or term count")
    if Counter(term["family"] for term in terms) != manifest["counts"]:
        raise ValueError("unexpected family counts")
    ids = {term["id"] for term in terms}
    if len(ids) != len(terms) or any(set(term["see"]) - ids for term in terms):
        raise ValueError("release has duplicate IDs or broken related terms")
    return data, document


def article(term: dict, by_id: dict, tag: str) -> str:
    escape = html.escape
    term_id = escape(term["id"], quote=True)
    family = escape(term["family"], quote=True)
    search = escape(f'{term["term"]} {term["definition"]}'.casefold(), quote=True)
    example = render_example(term["example"]).replace("<pre>", '<pre tabindex="0">')
    result = [
        f'<article id="{term_id}" class="term lab-card" data-family="{family}" data-search="{search}">',
        f'<h3 class="term-title"><a href="#{term_id}">{escape(HEADING_NAMES.get(term["term"], term["term"]))}</a></h3>',
        f'<p class="tag tag-{family}">{escape(term["family"].title())}</p>',
        f'<p class="definition">{render_inline(term["definition"])}</p>',
        f'<div class="example">{example}</div>',
    ]
    if term["see"]:
        links = ", ".join(
            f'<a href="#{escape(related, quote=True)}">{escape(HEADING_NAMES.get(by_id[related]["term"], by_id[related]["term"]))}</a>'
            for related in term["see"]
        )
        result.append(f'<p class="see">See Also: {links}</p>')
    standard = term["standard"]
    if standard:
        url = f'https://standards.hypertrial.ai/{tag}/{standard["id"]}/#{standard["anchor"]}'
        title = STANDARD_NAMES.get(standard["id"], standard["id"].replace("-", " ").title())
        result.append(f'<p class="standard">Standard: <a href="{escape(url, quote=True)}">{escape(title)}</a></p>')
    result.append("</article>")
    return "\n".join(result)


def content(document: dict, version: str) -> str:
    terms = sorted(document["terms"], key=lambda item: (item["term"].casefold(), item["id"]))
    by_id = {term["id"]: term for term in terms}
    groups: dict[str, list[dict]] = {}
    for term in terms:
        first = term["term"][:1].upper()
        letter = first if first.isascii() and first.isalpha() else "#"
        groups.setdefault(letter, []).append(term)
    group_id = lambda letter: "group-Other" if letter == "#" else f"group-{letter}"
    letters = "".join(f'<a href="#{group_id(letter)}">{letter}</a>' for letter in groups)
    sections = []
    for letter, group in groups.items():
        entries = "\n".join(article(term, by_id, document["standards"]["tag"]) for term in group)
        sections.append(f'<section class="group" id="{group_id(letter)}"><h2 class="group-title">{letter}</h2><div class="term-grid">\n{entries}</div></section>')
    editions = " · ".join(
        f'<a href="/{html.escape(v, quote=True)}/">{html.escape(v)}</a>' for v in RELEASES
    )
    editions = f'<p>Available Editions: {editions}</p>' if len(RELEASES) > 1 else ""
    intro = f'''<section id="search" class="glossary-tools lab-section" aria-labelledby="explore-heading">
<div class="home-grid glossary-tools-grid">
<div>
<h2 id="explore-heading">Explore the Glossary</h2>
<p class="lede">Browse {len(terms)} terms by letter or narrow the glossary by family and keyword.</p>
{version_link("handbook", version)}
<noscript><p>Browse the terms below by letter. Search and filters require JavaScript.</p></noscript>
</div>
<div class="controls lab-card">
<form class="search" role="search"><label for="search-input">Search Terms and Definitions</label><input id="search-input" type="search" autocomplete="off" spellcheck="false" placeholder="Search Terms or Press /"></form>
<div class="filters" role="group" aria-label="Filter by Family">
<button type="button" class="chip" data-filter="assurance" aria-pressed="true">Assurance</button>
<button type="button" class="chip" data-filter="data" aria-pressed="true">Data</button>
<button type="button" class="chip" data-filter="standards" aria-pressed="true">Standards</button>
</div>
<div class="filter-status"><p id="count" aria-live="polite">{len(terms)} of {len(terms)} terms</p>
<button type="button" id="reset-filters" hidden>Reset Filters</button></div>
<p id="empty" class="empty" hidden>No matches. Try another keyword or reset the filters.</p>
</div>
</div>
<nav class="letters" aria-label="Jump to Letter">'''
    ending = '''</nav></section>
''' + "\n".join(sections) + f'''
<div class="glossary-credit"><p>Terms are by Hypertrial Labs and available under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Site code is MIT.</p><p><a href="/{html.escape(version, quote=True)}/terms.json">Download terms.json</a> · <a href="https://github.com/hypertrial/handbook/releases/tag/{html.escape(version, quote=True)}">Release Notes</a></p>{editions}</div>'''
    return intro + letters + ending


def build() -> None:
    approved = {version: approved_data(version) for version in RELEASES}
    released_names = {term["term"] for _, document in approved.values() for term in document["terms"]}
    if set(HEADING_NAMES) - released_names:
        raise ValueError("heading names contain terms absent from approved releases")
    if any(source.casefold() != display.casefold() for source, display in HEADING_NAMES.items()):
        raise ValueError("heading names may differ from released terms only in capitalization")
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    copy_assets(OUT, "handbook", VERSION)
    (OUT / "glossary.css").write_bytes((ROOT / "publication" / "glossary.css").read_bytes())
    (OUT / "filter.js").write_bytes((ROOT / "publication" / "filter.js").read_bytes())
    for prefix in ("", *RELEASES):
        selected = prefix or VERSION
        data, document = approved[selected]
        target = OUT / prefix
        target.mkdir(parents=True, exist_ok=True)
        path = f"/{prefix}/" if prefix else "/"
        extra_head = '<link rel="stylesheet" href="/glossary.css"><script defer src="/filter.js"></script>'
        if prefix:
            extra_head += '<meta name="robots" content="noindex,follow">'
        rendered = page(
            "handbook", "Hypertrial Handbook",
            "Search Hypertrial’s glossary of software and data assurance terms.",
            path, content(document, selected), version=selected, extra_head=extra_head,
            hero=hero(
                "Hypertrial Handbook",
                "A glossary of assurance, data and engineering terms, with a definition and an example for each.",
                "Browse the Handbook", "#search", "View on GitHub",
                "https://github.com/hypertrial/handbook",
            ),
        )
        (target / "index.html").write_text(rendered, encoding="utf-8")
        (target / "terms.json").write_bytes(data)
    print(f"Built {len(approved)} approved Handbook edition(s) in {OUT}")


if __name__ == "__main__":
    build()
