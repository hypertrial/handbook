"""Checks for the released Handbook website and legacy compatibility output."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import tempfile
import unittest
from collections import Counter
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
        self.articles: list[dict[str, str]] = []
        self.preformatted: list[dict[str, str]] = []

    def handle_starttag(self, tag: str, attributes: list[tuple[str, str | None]]) -> None:
        attrs = {key: value or "" for key, value in attributes}
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])
        if tag == "article":
            self.articles.append(attrs)
        if tag == "pre":
            self.preformatted.append(attrs)


class PublicationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.out = Path(self.temp.name) / "site"

    def test_release_and_both_editions(self) -> None:
        with patch.object(publication, "OUT", self.out):
            publication.build()
        release = publication.RELEASE.read_bytes()
        self.assertEqual(hashlib.sha256(release).hexdigest(), publication.DIGEST)
        self.assertEqual((self.out / "terms.json").read_bytes(), release)
        self.assertEqual((self.out / "v1.0.0/terms.json").read_bytes(), release)
        data = json.loads(release)
        for path in ("index.html", "v1.0.0/index.html"):
            parser = SiteParser()
            document = (self.out / path).read_text(encoding="utf-8")
            parser.feed(document)
            header = document.split('</header>', 1)[0]
            self.assertLess(header.index('<summary>Research Labs</summary>'), header.index('<summary>Resources</summary>'))
            resources = header.split('<summary>Resources</summary>', 1)[1].split('</details>', 1)[0]
            self.assertEqual(resources.count('<a '), 3)
            self.assertLess(resources.index('>Standards</a>'), resources.index('>Handbook</a>'))
            self.assertLess(resources.index('>Handbook</a>'), resources.index('>Anki</a>'))
            for site in ('standards', 'handbook', 'anki'):
                self.assertIn(f'href="https://{site}.hypertrial.ai/"', resources)
            self.assertNotIn('target=', resources)
            self.assertEqual(document.count("<h1"), 1)
            self.assertIn("Explore the Glossary", document)
            self.assertIn('href="#search"', document)
            self.assertIn('id="search-input"', document)
            self.assertIn('id="reset-filters" hidden', document)
            self.assertIn('Browse the Handbook', document)
            self.assertIn('placeholder="Search Terms or Press /"', document)
            self.assertIn('aria-label="Filter by Family"', document)
            self.assertIn('aria-label="Jump to Letter"', document)
            self.assertIn('class="term lab-card"', document)
            self.assertNotIn("Editions:", document)
            self.assertTrue(parser.preformatted)
            self.assertTrue(all(pre.get("tabindex") == "0" for pre in parser.preformatted))
            self.assertEqual(len(parser.articles), 218)
            self.assertEqual(Counter(a["data-family"] for a in parser.articles), {"assurance": 82, "data": 43, "standards": 93})
            self.assertEqual(len(parser.ids), len(set(parser.ids)))
            self.assertEqual({a["id"] for a in parser.articles}, {a["id"] for a in data["terms"]})
            self.assertTrue(all(link[1:] in parser.ids for link in parser.links if link.startswith("#")))
            expected = {
                f'https://standards.hypertrial.ai/v1.0.0/{term["standard"]["id"]}/#{term["standard"]["anchor"]}'
                for term in data["terms"] if term["standard"]
            }
            self.assertTrue(expected.issubset(set(parser.links)))
            self.assertIn("https://creativecommons.org/licenses/by/4.0/", parser.links)
        self.assertIn('content="noindex,follow"', (self.out / "v1.0.0/index.html").read_text())

    def test_all_approved_editions_remain_discoverable(self) -> None:
        _, document = publication.approved_data()
        with patch.object(publication, "RELEASES", {"v1.0.0": {}, "v2.0.0": {}}):
            rendered = publication.content(document, "v1.0.0")
        self.assertIn('href="/v1.0.0/"', rendered)
        self.assertIn('href="/v2.0.0/"', rendered)
        self.assertIn('href="/v1.0.0/terms.json"', rendered)
        self.assertIn('https://github.com/hypertrial/handbook/releases/tag/v1.0.0', rendered)

    def test_heading_names_are_only_capitalization_changes(self) -> None:
        _, document = publication.approved_data()
        released = {term["term"] for version in publication.RELEASES
                    for term in publication.approved_data(version)[1]["terms"]}
        self.assertTrue(set(publication.HEADING_NAMES).issubset(released))
        for original, heading in publication.HEADING_NAMES.items():
            self.assertEqual(original.casefold(), heading.casefold())
        rendered = publication.content(document, "v1.0.0")
        self.assertIn('>Abstract Interpretation</a></h3>', rendered)
        self.assertIn('>ACID</a></h3>', rendered)
        self.assertIn('>Claims and Evidence</a>', rendered)
        self.assertNotIn('>Claims And Evidence</a>', rendered)
        term = next(term for term in document["terms"] if term["see"] and any(
            related["term"] in publication.HEADING_NAMES
            for related in document["terms"] if related["id"] in term["see"]
        ))
        by_id = {item["id"]: item for item in document["terms"]}
        article = publication.article(term, by_id, document["standards"]["tag"])
        related = next(by_id[id_]["term"] for id_ in term["see"]
                       if by_id[id_]["term"] in publication.HEADING_NAMES)
        self.assertIn('See Also:', article)
        self.assertIn(f'>{publication.HEADING_NAMES[related]}</a>', article)

    def test_unknown_standard_name_uses_generated_fallback(self) -> None:
        _, document = publication.approved_data()
        term = dict(document["terms"][0], standard={"id": "new-standard", "anchor": "scope"})
        by_id = {item["id"]: item for item in document["terms"]}
        rendered = publication.article(term, by_id, "v1.0.0")
        self.assertIn('href="https://standards.hypertrial.ai/v1.0.0/new-standard/#scope">New Standard</a>', rendered)

    def test_invalid_heading_name_fails_closed(self) -> None:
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
