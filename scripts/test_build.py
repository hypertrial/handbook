"""Tests for build.py: determinism, terms.json shape, escaping, links and code blocks."""

from __future__ import annotations

import contextlib
import html
import io
import json
import tempfile
import unittest
from pathlib import Path
from typing import Any

import build
from handbook_fixture import EVIDENCE_REUSE, FIXTURE_COMMIT, GATE, INDEX, make_repo, write_upstream
from handbook_lib import load_repository, sha256_hex

PASSING_EXAMPLE = (
    "Example: A passing run from yesterday counts only if the code and tools are unchanged."
)
STANDARD_URL = "https://github.com/hypertrial/standards/blob/v1.0.0/standards/make.md#terms"


class BuildTests(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.scratch = Path(temp.name)
        self.root = self.scratch / "repo"
        self.root.mkdir()
        make_repo(self.root)

    def write_term(self, term_id: str, text: str) -> None:
        (self.root / "terms" / f"{term_id}.md").write_text(text, encoding="utf-8")

    def render(self) -> build.Outputs:
        return build.render(load_repository(self.root))

    def document(self) -> dict[str, Any]:
        loaded: dict[str, Any] = json.loads(self.render().terms_json)
        return loaded

    def page(self) -> str:
        return self.render().index_html

    def article(self, term_id: str) -> str:
        page = self.page()
        start = page.index(f'<article id="{term_id}"')
        return page[start : page.index("</article>", start)]

    def run_build(self, out: Path) -> int:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return build.main(["--root", str(self.root), "--out", str(out)])

    def test_output_is_deterministic(self) -> None:
        self.assertEqual(self.render(), self.render())
        first = self.scratch / "first"
        second = self.scratch / "second"
        self.assertEqual(self.run_build(first), 0)
        self.assertEqual(self.run_build(second), 0)
        for relative in ["terms.json", "site/index.html", "site/terms.json", "site/.nojekyll"]:
            self.assertEqual(
                (first / relative).read_bytes(), (second / relative).read_bytes(), relative
            )

    def test_writes_terms_json_and_single_page_site(self) -> None:
        out = self.scratch / "dist"
        self.assertEqual(self.run_build(out), 0)
        self.assertEqual(
            (out / "site" / "terms.json").read_bytes(), (out / "terms.json").read_bytes()
        )
        self.assertEqual((out / "site" / ".nojekyll").read_bytes(), b"")
        self.assertTrue(
            (out / "site" / "index.html").read_text(encoding="utf-8").startswith("<!DOCTYPE html>")
        )

    def test_refuses_invalid_repository_and_writes_nothing(self) -> None:
        (self.root / "terms" / "core-target.md").unlink()
        out = self.scratch / "dist"
        stderr = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(stderr):
            status = build.main(["--root", str(self.root), "--out", str(out)])
        self.assertEqual(status, 1)
        self.assertIn("missing file for standards term 'core-target'", stderr.getvalue())
        self.assertFalse(out.exists())

    def test_terms_json_shape_and_order(self) -> None:
        document = self.document()
        self.assertEqual(set(document), {"schema", "version", "standards", "site", "terms"})
        self.assertEqual(document["schema"], 1)
        self.assertEqual(document["version"], "1.0.0")
        index_sha = sha256_hex((self.root / "upstream" / "standards.json").read_bytes())
        self.assertEqual(
            document["standards"],
            {"tag": "v1.0.0", "commit": FIXTURE_COMMIT, "sha256": index_sha},
        )
        self.assertEqual(document["site"], "https://hypertrial.github.io/handbook/")
        self.assertEqual(
            [entry["term"] for entry in document["terms"]],
            ["Core target", "Evidence reuse", "Gate", "Source file"],
        )
        entries = {entry["id"]: entry for entry in document["terms"]}
        gate = entries["gate"]
        self.assertEqual(
            set(gate), {"id", "term", "family", "definition", "example", "see", "standard", "url"}
        )
        self.assertEqual(gate["family"], "standards")
        self.assertEqual(gate["see"], ["core-target"])
        self.assertEqual(gate["standard"], {"id": "make", "anchor": "terms", "url": STANDARD_URL})
        self.assertEqual(gate["url"], "https://hypertrial.github.io/handbook/#gate")
        self.assertIsNone(entries["evidence-reuse"]["standard"])
        self.assertEqual(entries["evidence-reuse"]["see"], ["gate"])

    def test_terms_json_has_sorted_keys_and_trailing_newline(self) -> None:
        text = self.render().terms_json
        self.assertTrue(text.endswith("\n"))
        expected = json.dumps(json.loads(text), indent=2, sort_keys=True, ensure_ascii=False) + "\n"
        self.assertEqual(text, expected)

    def test_script_tags_in_text_are_escaped(self) -> None:
        self.write_term(
            "evidence-reuse",
            EVIDENCE_REUSE.replace(
                "Reusing a prior check result only when its inputs still match.",
                "Never paste <script>alert(1)</script> into a term.",
            ),
        )
        page = self.page()
        self.assertIn("Never paste &lt;script&gt;alert(1)&lt;/script&gt; into a term.", page)
        self.assertNotIn("<script>alert(1)", page)

    def test_see_also_links_point_at_term_ids(self) -> None:
        self.assertIn('<a href="#core-target">Core target</a>', self.article("gate"))
        self.assertIn('<a href="#gate">Gate</a>', self.article("evidence-reuse"))

    def test_code_block_is_rendered_and_escaped(self) -> None:
        self.write_term(
            "evidence-reuse",
            EVIDENCE_REUSE.replace(
                PASSING_EXAMPLE,
                "Example: Filter the rows:\n\n```sql\nSELECT '<x>' FROM t;\n```",
            ),
        )
        article = self.article("evidence-reuse")
        self.assertIn("<p>Filter the rows:</p>", article)
        expected_code = html.escape("SELECT '<x>' FROM t;")
        self.assertIn(f'<pre><code class="language-sql">{expected_code}</code></pre>', article)

    def test_inline_code_and_paragraphs(self) -> None:
        self.write_term(
            "evidence-reuse",
            EVIDENCE_REUSE.replace(
                "Reusing a prior check result only when its inputs still match.",
                "Run `make ci` before a push.",
            ).replace(
                PASSING_EXAMPLE,
                "Example: First paragraph.\n\nSecond paragraph.",
            ),
        )
        article = self.article("evidence-reuse")
        self.assertIn('<p class="definition">Run <code>make ci</code> before a push.</p>', article)
        self.assertIn("<p>First paragraph.</p>", article)
        self.assertIn("<p>Second paragraph.</p>", article)

    def test_standard_link_names_the_standard(self) -> None:
        self.assertIn(f'<a href="{STANDARD_URL}">Make command standard</a>', self.article("gate"))
        self.assertNotIn("Standard:", self.article("evidence-reuse"))

    def test_every_term_has_an_article_and_letter_group(self) -> None:
        page = self.page()
        for term_id in ["core-target", "evidence-reuse", "gate", "source-file"]:
            self.assertEqual(page.count(f'<article id="{term_id}"'), 1)
        self.assertIn('<section class="group" id="group-G">', page)
        self.assertIn('<a href="#group-G">G</a>', page)
        self.assertIn('<p id="count" class="count" aria-live="polite">4 of 4 terms</p>', page)

    def test_page_has_no_external_resources_or_leftover_placeholders(self) -> None:
        page = self.page()
        self.assertNotIn("{{", page)
        for forbidden in ["<link", "<img", "@import", "@font-face", ' src="']:
            self.assertNotIn(forbidden, page)

    def test_inline_helpers_escape_everything_but_code_spans(self) -> None:
        self.assertEqual(
            build.render_inline("a < `b < c` & d"), "a &lt; <code>b &lt; c</code> &amp; d"
        )
        self.assertEqual(build.render_example(""), "")


class BuildSafetyAndEscapingTests(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.scratch = Path(temp.name)
        self.root = self.scratch / "repo"
        self.root.mkdir()
        make_repo(self.root)

    def page(self) -> str:
        return build.render(load_repository(self.root)).index_html

    def test_term_title_is_escaped(self) -> None:
        title = "<img src=x onerror=alert(1)>"
        (self.root / "terms" / "gate.md").write_text(GATE.replace("term: Gate", f"term: {title}"))
        page = self.page()
        self.assertIn(html.escape(title), page)
        self.assertNotIn("<img", page)

    def test_see_also_titles_are_escaped(self) -> None:
        title = "<b>Core</b>"
        core = (self.root / "terms" / "core-target.md").read_text()
        (self.root / "terms" / "core-target.md").write_text(
            core.replace("term: Core target", f"term: {title}")
        )
        page = self.page()
        self.assertIn(f'<a href="#core-target">{html.escape(title)}</a>', page)
        self.assertNotIn("<b>Core</b>", page)

    def test_standard_titles_are_escaped(self) -> None:
        index = json.loads(json.dumps(INDEX))
        index["standards"][0]["title"] = "<i>Make</i> standard"
        write_upstream(self.root, index)
        page = self.page()
        self.assertIn(html.escape("<i>Make</i> standard"), page)
        self.assertNotIn("<i>Make</i>", page)

    def test_terms_json_records_the_commit(self) -> None:
        doc = json.loads(build.render(load_repository(self.root)).terms_json)
        self.assertEqual(doc["standards"]["commit"], FIXTURE_COMMIT)

    def test_controls_are_gated_behind_a_js_class(self) -> None:
        page = self.page()
        self.assertIn('<html lang="en">', page)
        self.assertIn('classList.add("js")', page)
        self.assertIn('<div class="controls">', page)

    def test_output_guard_refuses_repository_and_source_paths(self) -> None:
        refused = [
            Path("/"),
            self.root,
            self.root / "site",
            self.root / "terms",
            self.root / "upstream",
            self.root / "scripts",
            self.scratch,
            build.SITE_TEMPLATE_DIR,
        ]
        for out in refused:
            with self.subTest(str(out)):
                self.assertIsNotNone(build.unsafe_output(out, self.root))
        self.assertIsNone(build.unsafe_output(self.scratch / "dist", self.root))

    def test_output_guard_refuses_a_directory_that_holds_sources(self) -> None:
        holder = self.scratch / "holder"
        (holder / "site").mkdir(parents=True)
        (holder / "site" / "template.html").write_text("x")
        self.assertIsNotNone(build.unsafe_output(holder, self.root))

    def test_main_refuses_empty_and_repository_outputs_and_writes_nothing(self) -> None:
        stderr = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(stderr):
            self.assertEqual(build.main(["--root", str(self.root), "--out", ""]), 2)
            self.assertEqual(build.main(["--root", str(self.root), "--out", str(self.root)]), 2)
        self.assertIn("refusing", stderr.getvalue())
        self.assertFalse((self.root / "site").exists())
        self.assertFalse((self.root / "terms.json").exists())


if __name__ == "__main__":
    unittest.main()
