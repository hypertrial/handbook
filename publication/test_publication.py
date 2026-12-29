"""Checks for the released Handbook website and legacy compatibility output."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "publication"))


def load_module(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "publication" / f"{name}.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


publication = load_module("build")
compat = load_module("compat")


class SiteParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.links: list[str] = []
        self.link_attributes: list[dict[str, str | None]] = []
        self.terms: list[str] = []
        self.headings = 0

    def handle_starttag(self, tag: str, attributes: list[tuple[str, str | None]]) -> None:
        attrs = {key: value or "" for key, value in attributes}
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])
            self.link_attributes.append(dict(attributes))
            if "data-term-link" in attrs:
                self.terms.append(attrs["href"])
        if tag == "h1":
            self.headings += 1


class PublicationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.out = Path(self.temp.name) / "site"

    def build_site(self, preview: bool = False) -> None:
        with patch.object(publication, "OUT", self.out), patch.dict(
            "os.environ", {"HYPERTRIAL_PREVIEW": "1" if preview else "0"}
        ):
            publication.build()

    def test_release_pages_and_legacy_anchors(self) -> None:
        self.build_site()
        release = publication.RELEASE.read_bytes()
        self.assertEqual(hashlib.sha256(release).hexdigest(), publication.DIGEST)
        data = json.loads(release)
        approvals = json.loads(publication.DECK_MANIFEST.read_text())["releases"]
        deck = approvals.get(publication.VERSION)
        for prefix in ("", "v1.0.0/"):
            root = self.out / prefix
            self.assertEqual((root / "terms.json").read_bytes(), release)
            parser = SiteParser()
            parser.feed((root / "index.html").read_text(encoding="utf-8"))
            self.assertEqual(parser.headings, 1)
            self.assertIn("search", parser.ids)
            self.assertIn("top", parser.ids)
            self.assertEqual(len(parser.ids), len(set(parser.ids)))
            self.assertTrue({term["id"] for term in data["terms"]}.issubset(parser.ids))
            overview = (root / "index.html").read_text(encoding="utf-8")
            downloads = [link for link in parser.link_attributes
                         if link.get("href") == "/v1.0.0/terms.json" and "download" in link]
            self.assertEqual(len(downloads), 1)
            self.assertNotIn('data-family-filter=', overview)
            self.assertIn(f'href="/{prefix}browse/"', overview)
            self.assertIn(f'href="/{prefix}browse/?family=assurance"', overview)
            self.assertIn(f'id="verification" href="/{prefix}verification/"', overview)
            self.assertIn(f'id="group-A" href="/{prefix}browse/#group-A"', overview)
            browse = (root / "browse/index.html").read_text(encoding="utf-8")
            browse_parser = SiteParser()
            browse_parser.feed(browse)
            self.assertEqual(browse_parser.headings, 1)
            self.assertEqual(len(browse_parser.ids), len(set(browse_parser.ids)))
            self.assertEqual(browse.count('data-index-term '), len(data["terms"]))
            self.assertEqual(browse.count('class="item-family"'), len(data["terms"]))
            self.assertEqual(browse.count('data-family-filter='), len(publication.FAMILIES))
            self.assertNotIn('data-family-filter=', browse.split('<article class="doc-content">')[0])
            self.assertIn('href="#browse-letters"', browse)
            for letter in {publication.letter(term) for term in data["terms"]}:
                self.assertEqual(browse.count(f'href="#group-{letter}"'), 3)
            self.assertIn('href="/v1.0.0/browse/"', browse)
            self.assertIn('aria-current="page">All terms (218)</a>', browse)
            self.assertIn('Browse by family', overview)
            self.assertIn('Versions and attribution', overview)
            self.assertIn('id="group-A"', browse)
            for term in data["terms"]:
                with self.subTest(prefix=prefix, term=term["id"]):
                    legacy = f'id="{term["id"]}" href="/{prefix}{term["id"]}/"'
                    self.assertIn(legacy, overview)
                    self.assertIn(legacy, browse)
                    page = (root / term["id"] / "index.html").read_text(encoding="utf-8")
                    page_parser = SiteParser()
                    page_parser.feed(page)
                    self.assertEqual(page_parser.headings, 1)
                    self.assertEqual(len(page_parser.ids), len(set(page_parser.ids)))
                    self.assertIn(publication.render_inline(term["definition"]), page)
                    self.assertIn(f'href="/{prefix}browse/?family={term["family"]}"', page)
                    self.assertIn(f'{term["family"].title()} terms</a>', page)
                    self.assertIn('id="example"', page)
                    self.assertEqual(page.count('href="#example"'), 2)
                    self.assertEqual(page.count('href="#related-terms"'), 2 if term["see"] else 0)
                    self.assertEqual(page.count('href="#related-resources"'), 2 if deck or term["standard"] else 0)
                    if deck or term["standard"]:
                        resources = page.split('<h2 id="related-resources">', 1)[1].split('<nav class="pager"', 1)[0]
                        self.assertIn('Related resources</h2>', resources)
                        if term["standard"]:
                            standard = term["standard"]
                            url = (f'https://standards.hypertrial.ai/{data["standards"]["tag"]}/'
                                   f'{standard["id"]}/#{standard["anchor"]}')
                            self.assertIn(f'href="{url}"', resources)
                            if standard["id"] == "make":
                                self.assertIn(f'href="{url}">Make Command Standard</a>', resources)
                    if deck:
                        url = f'https://anki.hypertrial.ai/{deck["deck_version"]}/cards/{term["id"]}/'
                        self.assertIn(f'href="{url}">Preview in Anki</a>', resources)
                    else:
                        self.assertNotIn("Preview in Anki", page)
                    self.assertIn("https://creativecommons.org/licenses/by/4.0/", page)
                    for related in term["see"]:
                        self.assertIn(f'href="/{prefix}{related}/"', page)
            self.assertIn('href="https://github.com/hypertrial/handbook/releases/tag/v1.0.0"', (root / "index.html").read_text())
            index = json.loads((root / "resources-search/v1.json").read_text())
            self.assertEqual(index["count"], len(data["terms"]))
            self.assertEqual({entry["id"] for entry in index["entries"]}, {term["id"] for term in data["terms"]})
            for entry in index["entries"]:
                self.assertEqual(entry["path"], f'/{prefix}{entry["id"]}/')
        self.assertIn('content="noindex,follow"', (self.out / "v1.0.0/verification/index.html").read_text())

    def test_production_links_require_explicit_approval(self) -> None:
        manifest = Path(self.temp.name) / "production.json"
        record = {
            "deck_version": "v1.0.0",
            "handbook_commit": publication.COMMIT,
            "terms_sha256": publication.DIGEST,
        }
        for approved in (False, True):
            with self.subTest(approved=approved), patch.object(publication, "DECK_MANIFEST", manifest):
                releases = {publication.VERSION: record} if approved else {}
                manifest.write_text(json.dumps({"schema": 1, "releases": releases}))
                self.build_site()
                for prefix in ("", "v1.0.0/"):
                    page = (self.out / prefix / "verification/index.html").read_text()
                    self.assertEqual("Preview in Anki" in page, approved)
                    self.assertEqual("https://anki.hypertrial.ai/v1.0.0/cards/verification/" in page, approved)

    def test_preview_links_and_incompatible_manifest(self) -> None:
        self.build_site(preview=True)
        page = (self.out / "v1.0.0/verification/index.html").read_text()
        self.assertIn('href="https://anki.hypertrial.ai/v1.0.0/cards/verification/"', page)
        bad = Path(self.temp.name) / "bad.json"
        bad.write_text(json.dumps({"schema": 1, "releases": {"v1.0.0": {
            "deck_version": "v1.0.0", "handbook_commit": publication.COMMIT, "terms_sha256": "bad"}}}))
        with patch.object(publication, "DECK_MANIFEST", bad), patch.dict("os.environ", {"HYPERTRIAL_PREVIEW": "0"}), self.assertRaises(ValueError):
            publication.decks()

    def test_heading_names_are_only_capitalization_changes(self) -> None:
        for names in ({"Not a released term": "Not a Released Term"},
                      {"Abstract interpretation": "Changed meaning"}):
            with self.subTest(names=names), patch.object(publication, "HEADING_NAMES", names):
                with patch.object(publication, "OUT", self.out), self.assertRaises(ValueError):
                    publication.build()

    def test_bad_release_digest_fails_closed(self) -> None:
        bad = Path(self.temp.name) / "terms.json"
        bad.write_text("{}", encoding="utf-8")
        with patch.object(publication, "RELEASE", bad), self.assertRaises(ValueError):
            publication.approved_data()

    def test_compatibility_output_preserves_feed_and_fragment(self) -> None:
        with patch.object(compat, "OUT", self.out):
            compat.main()
        self.assertEqual((self.out / "terms.json").read_bytes(), publication.RELEASE.read_bytes())
        script = (self.out / "redirect.js").read_text()
        self.assertIn('https://handbook.hypertrial.ai/', script)
        self.assertIn('window.location.search + window.location.hash', script)
        self.assertIn('href="https://handbook.hypertrial.ai/"', (self.out / "index.html").read_text())


if __name__ == "__main__":
    unittest.main()
