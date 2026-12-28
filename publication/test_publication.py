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
            self.assertIn("Hypertrial Labs · Glossary", document)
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
