"""Build the public Handbook from the selected, immutable release data."""

from __future__ import annotations

import hashlib
import html
import json
import os
import re
import shutil
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build import render_example, render_inline  # noqa: E402
from heading_names import HEADING_NAMES, STANDARD_NAMES  # noqa: E402
from shared.layout import alphabet_nav, copy_assets, page, resource_nav, resource_overview, write_search  # noqa: E402

VERSION = "v1.0.0"
COMMIT = "26e571c7cef0604c3a7c727878901cd51806e7a5"
DIGEST = "4ec649984aa6ad1745d6ae4f9a8f5a4d270818bd03feeee21496fb4c9d79fa8e"
RELEASE = ROOT / "publication" / "releases" / VERSION / "terms.json"
RELEASES = {
    "v1.0.0": {
        "commit": COMMIT,
        "sha256": DIGEST,
        "counts": {"assurance": 82, "data": 43, "standards": 93},
    },
}
OUT = ROOT / "dist" / "site"
DECK_MANIFEST = ROOT / "publication" / "anki-releases.json"
PREVIEW_MANIFEST = ROOT / "publication" / "anki-preview.json"
FAMILIES = ("assurance", "data", "standards")
RESERVED = {"browse", "assets", "404.html", "index.html", "terms.json", "resources-search", "glossary.css", "filter.js"}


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
    if any(not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", id_) or id_ in RESERVED or id_ in RELEASES or re.fullmatch(r"v[0-9]+(?:-[0-9]+)*", id_) for id_ in ids):
        raise ValueError("release has an unsafe or reserved term ID")
    return data, document


def decks() -> dict:
    """Validate the reviewed manifest before generating any compatible links."""
    path = PREVIEW_MANIFEST if os.environ.get("HYPERTRIAL_PREVIEW") == "1" else DECK_MANIFEST
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if manifest.get("schema") != 1 or not isinstance(manifest.get("releases"), dict):
        raise ValueError("invalid approved Anki manifest")
    for tag, entry in manifest["releases"].items():
        if tag not in RELEASES or entry.get("handbook_commit") != RELEASES[tag]["commit"] or entry.get("terms_sha256") != RELEASES[tag]["sha256"]:
            raise ValueError(f"incompatible Anki manifest entry for {tag}")
        if not re.fullmatch(r"v(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)", entry.get("deck_version", "")):
            raise ValueError("invalid deck version")
    return manifest["releases"]


def name(term: dict) -> str:
    return HEADING_NAMES.get(term["term"], term["term"])


def letter(term: dict) -> str:
    first = term["term"][:1].upper()
    return first if first.isascii() and first.isalpha() else "Other"


def sidebar(terms: list[dict], prefix: str, active: str = "", *, browse_page: bool = False) -> str:
    e = html.escape
    counts = Counter(t["family"] for t in terms)
    families = "".join(
        f'<label><input type="checkbox" data-family-filter="{family}" checked> {family.title()} <span>{counts[family]}</span></label>'
        for family in FAMILIES
    )
    def term_link(term: dict) -> str:
        current = ' aria-current="page"' if term["id"] == active else ""
        return (f'<a data-term-link data-term-id="{e(term["id"], quote=True)}" data-family="{e(term["family"], quote=True)}" '
                f'href="{prefix}/{e(term["id"], quote=True)}/"{current}>{e(name(term))}</a>')

    selected = ' aria-current="page"' if browse_page else ""
    browse = (
        f'<a href="{prefix}/browse/"{selected}>All terms ({len(terms)})</a>'
        '<fieldset class="handbook-filters"><legend>Filter by family</legend>' + families + '</fieldset>'
        f'<p class="handbook-count" aria-live="polite">{len(terms)} of {len(terms)} terms</p>'
        '<button type="button" class="handbook-reset" hidden>Reset filters</button>'
        '<p class="handbook-empty" hidden>No terms match these filters.</p>'
        + alphabet_nav([(name(t), term_link(t), t["id"] == active) for t in terms])
    )
    reference = (
        f'<a href="{prefix}/#reference">Terms and licence</a>'
        f'<a href="{prefix}/#versions">Release history</a>'
    )
    return resource_nav(prefix, browse, reference, home=not active and not browse_page)


def overview(terms: list[dict], prefix: str, version: str) -> tuple[str, str]:
    e = html.escape
    counts = Counter(t["family"] for t in terms)
    started = (
        f'<ul class="index-list overview-list"><li><a href="{prefix}/browse/">Browse all terms ({len(terms)})</a></li></ul>'
    )
    browse = '<ul class="index-list overview-list">' + "".join(
        f'<li><a href="{prefix}/browse/?family={family}">{family.title()} ({counts[family]})</a></li>'
        for family in FAMILIES
    ) + '</ul>'
    reference = (
        f'<ul class="index-list overview-list"><li><a href="/{e(version, quote=True)}/terms.json">Download terms.json</a></li>'
        f'<li><a href="https://github.com/hypertrial/handbook/releases/tag/{e(version, quote=True)}">Release notes</a></li></ul>'
    )
    version_links = " · ".join(
        f'<a href="/{e(tag, quote=True)}/">Handbook {e(tag)}</a>' for tag in RELEASES
    )
    versions = (f'<p>{version_links}</p>'
                '<p>Terms are by Hypertrial Labs and available under '
                '<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Site code is MIT.</p>')
    # Bookmarks on the former single-page glossary stay actionable without scripts.
    fallback_terms = "".join(
        f'<a class="legacy-fallback" id="{e(t["id"], quote=True)}" href="{prefix}/{e(t["id"], quote=True)}/">Open {e(name(t))}</a>'
        for t in terms
    )
    fallback_groups = "".join(
        f'<a class="legacy-fallback" id="group-{e(key, quote=True)}" href="{prefix}/browse/#group-{e(key, quote=True)}">Browse {e(key)} terms</a>'
        for key in dict.fromkeys(letter(t) for t in terms)
    )
    before = (f'<span id="search"></span><span id="top" data-handbook-overview data-prefix="{e(prefix, quote=True)}"></span>'
              f'<noscript>{fallback_terms}{fallback_groups}</noscript>')
    return resource_overview("handbook", "A glossary of assurance, data and engineering terms, with a definition and an example for each.",
                             started, browse, reference, versions, before=before)


def browse(terms: list[dict], prefix: str) -> str:
    e = html.escape
    groups = []
    for key in dict.fromkeys(letter(t) for t in terms):
        items = "".join(
            f'<li data-index-term data-family="{e(t["family"], quote=True)}"><a id="{e(t["id"], quote=True)}" '
            f'href="{prefix}/{e(t["id"], quote=True)}/">{e(name(t))}</a></li>'
            for t in terms if letter(t) == key
        )
        groups.append(f'<section data-index-group id="group-{e(key)}"><h2>{e(key)}</h2><ul class="index-list">{items}</ul></section>')
    letters = " ".join(f'<a href="#group-{e(key)}">{e(key)}</a>' for key in dict.fromkeys(letter(t) for t in terms))
    return (f'<h1 id="top" tabindex="-1">Browse terms</h1><p class="lede">Browse {len(terms)} terms by letter<span class="filter-hint"> or filter by family<span class="filter-mobile"> in Menu</span></span>.</p>'
            '<noscript><p>Family filters require JavaScript. All terms are listed below.</p></noscript>'
            f'<div class="handbook-overview-status"><p class="handbook-overview-count" aria-live="polite">{len(terms)} of {len(terms)} terms</p>'
            '<button type="button" class="handbook-overview-reset" hidden>Reset filters</button></div>'
            '<h2 id="browse-letters">Browse by letter</h2>'
            '<p class="handbook-overview-empty" hidden>No terms match these filters. Reset filters to see all terms.</p>'
            f'<nav class="letters" aria-label="Jump to letter">{letters}</nav>'
            + "".join(groups))


def term_page(term: dict, terms: list[dict], prefix: str, document: dict, deck: dict | None) -> str:
    e = html.escape
    by_id = {item["id"]: item for item in terms}
    related = ", ".join(f'<a href="{prefix}/{e(id_, quote=True)}/">{e(name(by_id[id_]))}</a>' for id_ in term["see"])
    example = render_example(term["example"]).replace("<pre>", '<pre tabindex="0">')
    result = [f'<p class="term-family">{e(term["family"].title())}</p><h1>{e(name(term))}</h1>',
              f'<p class="lede">{render_inline(term["definition"])}</p>',
              '<h2 id="example">Example</h2>', f'<div class="example">{example}</div>']
    if related:
        result.append(f'<h2 id="related-terms">Related terms</h2><p>{related}</p>')
    standard = term["standard"]
    if standard:
        tag = document["standards"]["tag"]
        url = f'https://standards.hypertrial.ai/{tag}/{standard["id"]}/#{standard["anchor"]}'
        title = STANDARD_NAMES.get(standard["id"], standard["id"].replace("-", " ").title())
        result.append(f'<p>Standard: <a href="{e(url, quote=True)}">{e(title)}</a></p>')
    if deck:
        url = f'https://anki.hypertrial.ai/{deck["deck_version"]}/cards/{term["id"]}/'
        result.append(f'<p><a href="{e(url, quote=True)}">Preview in Anki</a></p>')
    pos = terms.index(term)
    previous = f'<a href="{prefix}/{e(terms[pos-1]["id"], quote=True)}/">← {e(name(terms[pos-1]))}</a>' if pos else '<span></span>'
    following = f'<a href="{prefix}/{e(terms[pos+1]["id"], quote=True)}/">{e(name(terms[pos+1]))} →</a>' if pos + 1 < len(terms) else '<span></span>'
    result.append(f'<nav class="pager" aria-label="Adjacent terms">{previous}{following}</nav>')
    result.append('<p class="glossary-credit">Terms are by Hypertrial Labs and available under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>')
    return "\n".join(result)


def build() -> None:
    approved = {version: approved_data(version) for version in RELEASES}
    released_names = {term["term"] for _, document in approved.values() for term in document["terms"]}
    if set(HEADING_NAMES) - released_names:
        raise ValueError("heading names contain terms absent from approved releases")
    if any(source.casefold() != display.casefold() for source, display in HEADING_NAMES.items()):
        raise ValueError("heading names may differ from released terms only in capitalization")
    compatible = decks()
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    copy_assets(OUT, "handbook", VERSION)
    for asset in ("glossary.css", "filter.js"):
        shutil.copyfile(ROOT / "publication" / asset, OUT / asset)
    extra = '<link rel="stylesheet" href="/glossary.css"><script defer src="/filter.js"></script>'
    all_ids = {version: {t["id"] for t in doc["terms"]} for version, (_, doc) in approved.items()}
    for variant in ("", *RELEASES):
        version = variant or VERSION
        prefix = f"/{variant}" if variant else ""
        data, document = approved[version]
        terms = sorted(document["terms"], key=lambda item: (item["term"].casefold(), item["id"]))
        target = OUT / variant
        target.mkdir(parents=True, exist_ok=True)
        editions = {tag: f"/{tag}/" for tag in RELEASES}
        home, home_outline = overview(terms, prefix, version)
        (target / "index.html").write_text(page("handbook", "Hypertrial Handbook", "Search Hypertrial’s glossary of software and data assurance terms.",
            f"{prefix}/", home, version=version, extra_head=extra,
            sidebar=sidebar(terms, prefix), outline=home_outline, editions=editions, latest=VERSION), encoding="utf-8")
        browse_target = target / "browse"
        browse_target.mkdir()
        (browse_target / "index.html").write_text(page("handbook", "Browse terms", "Browse the Hypertrial Handbook by letter or family.",
            f"{prefix}/browse/", browse(terms, prefix), version=version, extra_head=extra,
            sidebar=sidebar(terms, prefix, browse_page=True), outline='<a href="#browse-letters">Browse by letter</a>',
            editions={tag: f"/{tag}/browse/" for tag in RELEASES}, latest=VERSION), encoding="utf-8")
        (target / "terms.json").write_bytes(data)
        entries = []
        for term in terms:
            id_ = term["id"]
            path = f"{prefix}/{id_}/"
            outline = '<a href="#example">Example</a>' + ('<a href="#related-terms">Related terms</a>' if term["see"] else '')
            editions = {tag: f"/{tag}/{id_}/" if id_ in all_ids[tag] else None for tag in RELEASES}
            directory = target / id_
            directory.mkdir()
            (directory / "index.html").write_text(page("handbook", name(term), term["definition"], path,
                term_page(term, terms, prefix, document, compatible.get(version)), version=version,
                extra_head=extra, sidebar=sidebar(terms, prefix, id_), outline=outline,
                editions=editions, latest=VERSION), encoding="utf-8")
            entries.append({"id": id_, "title": name(term), "path": path, "text": term["definition"] + " " + term["example"]})
        write_search(target, "handbook", version, entries)
    print(f"Built {len(approved)} approved Handbook edition(s) in {OUT}")


if __name__ == "__main__":
    build()
