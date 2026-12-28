"""Write dist/terms.json and the single-page site from terms/.

Usage: python3 scripts/build.py [--root DIR] [--out DIR]

Validates first and writes nothing when any problem exists, and refuses an
output path that would overlap the repository or its sources. Output is
deterministic: terms sorted by casefolded title, sorted keys, no timestamps
and a trailing newline.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Final

from handbook_lib import SCHEMA, Block, Index, Repository, Term, load_repository, split_example

REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_TEMPLATE_DIR = REPO_ROOT / "site"
SITE_URL: Final = "https://hypertrial.github.io/handbook/"
STANDARDS_URL: Final = "https://github.com/hypertrial/standards"
FAMILY_LABELS: Final = {"assurance": "Assurance", "data": "Data", "standards": "Standards"}
PLACEHOLDER: Final = re.compile(r"\{\{([A-Z]+)\}\}")
CODE_SPAN: Final = re.compile(r"`([^`\n]+)`")
LANGUAGE: Final = re.compile(r"[A-Za-z0-9_+-]+")
PROTECTED_NAMES: Final = ("site", "scripts", "terms", "upstream", ".git")
SOURCE_MARKERS: Final = ("scripts", "terms", "upstream", "VERSION", "site/template.html")


class BuildError(Exception):
    """The site template or repository cannot be rendered."""


@dataclass(frozen=True)
class Outputs:
    terms_json: str
    index_html: str


def render(repo: Repository, template_dir: Path = SITE_TEMPLATE_DIR) -> Outputs:
    if repo.index is None or repo.pin is None or repo.version is None:
        raise BuildError("repository has no valid VERSION or standards pin")
    tag = repo.pin.tag
    terms = sorted(repo.terms, key=lambda term: (term.term.casefold(), term.id))
    document: dict[str, object] = {
        "schema": SCHEMA,
        "version": repo.version,
        "standards": {"tag": tag, "commit": repo.pin.commit, "sha256": repo.pin.sha256},
        "site": SITE_URL,
        "terms": [_entry(term, tag) for term in terms],
    }
    terms_json = json.dumps(document, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    index_html = _render_site(terms, repo.index, tag, template_dir)
    return Outputs(terms_json=terms_json, index_html=index_html)


def unsafe_output(out: Path, root: Path) -> str | None:
    """Return the reason an output directory must be refused, or None when it is safe."""
    target = out.resolve()
    if target == Path(target.anchor):
        return "output path is the filesystem root"
    for repo in {root.resolve(), REPO_ROOT}:
        if target == repo or target in repo.parents:
            return "output path is or contains the repository root"
    protected = [SITE_TEMPLATE_DIR.resolve()]
    protected += [(root / name).resolve() for name in PROTECTED_NAMES]
    for source in protected:
        if target == source or source in target.parents:
            return f"output path is inside a source directory ({source.name})"
    for name in SOURCE_MARKERS:
        if (out / name).exists():
            return f"output path already holds handbook sources ({name})"
    return None


def write(out: Path, outputs: Outputs) -> None:
    site = out / "site"
    if site.exists():
        shutil.rmtree(site)
    site.mkdir(parents=True)
    _write(out / "terms.json", outputs.terms_json)
    _write(site / "index.html", outputs.index_html)
    _write(site / "terms.json", outputs.terms_json)
    _write(site / ".nojekyll", "")


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build dist/terms.json and dist/site/.")
    parser.add_argument(
        "--root",
        type=Path,
        default=REPO_ROOT,
        help="repository root to read (default: this repository)",
    )
    parser.add_argument(
        "--out",
        type=str,
        default=None,
        help="output directory (default: <root>/dist)",
    )
    args = parser.parse_args(argv)
    if args.out is not None and not args.out.strip():
        print("build: refusing an empty output path", file=sys.stderr)
        return 2
    out = Path(args.out) if args.out is not None else args.root / "dist"
    refusal = unsafe_output(out, args.root)
    if refusal is not None:
        print(f"build: refusing {out}: {refusal}", file=sys.stderr)
        return 2
    repo = load_repository(args.root)
    if repo.problems:
        for problem in repo.problems:
            print(problem.render(), file=sys.stderr)
        return 1
    try:
        outputs = render(repo)
    except BuildError as exc:
        print(f"build: {exc}", file=sys.stderr)
        return 1
    write(out, outputs)
    print(f"built {out}")
    return 0


def render_inline(text: str) -> str:
    """Escape text and turn `code spans` into <code> elements."""
    parts: list[str] = []
    position = 0
    for match in CODE_SPAN.finditer(text):
        parts.append(html.escape(text[position : match.start()]))
        parts.append(f"<code>{html.escape(match.group(1))}</code>")
        position = match.end()
    parts.append(html.escape(text[position:]))
    return "".join(parts)


def render_example(markdown: str) -> str:
    """Render an example with the same block split the validator uses."""
    blocks, _ = split_example(markdown.splitlines())
    rendered: list[str] = []
    for block in blocks:
        if block.code:
            rendered.append(_code_block(block))
        else:
            rendered.extend(_paragraphs(block))
    return "\n".join(rendered)


def _paragraphs(block: Block) -> list[str]:
    paragraphs: list[str] = []
    current: list[str] = []
    for line in [*block.lines, ""]:
        if line.strip():
            current.append(line.strip())
        elif current:
            paragraphs.append(f"<p>{render_inline(' '.join(current))}</p>")
            current = []
    return paragraphs


def _code_block(block: Block) -> str:
    match = LANGUAGE.match(block.language)
    css = f' class="language-{match.group(0)}"' if match else ""
    body = html.escape("\n".join(block.lines))
    return f"<pre><code{css}>{body}</code></pre>"


def _entry(term: Term, tag: str) -> dict[str, object]:
    standard: dict[str, str] | None = None
    if term.standard is not None:
        standard = {
            "id": term.standard.standard_id,
            "anchor": term.standard.anchor,
            "url": _standard_url(tag, term.standard.standard_id, term.standard.anchor),
        }
    return {
        "id": term.id,
        "term": term.term,
        "family": term.family,
        "definition": term.definition,
        "example": term.example,
        "see": list(term.see),
        "standard": standard,
        "url": f"{SITE_URL}#{term.id}",
    }


def _standard_url(tag: str, standard_id: str, anchor: str) -> str:
    return f"{STANDARDS_URL}/blob/{tag}/standards/{standard_id}.md#{anchor}"


def _render_site(terms: Sequence[Term], index: Index, tag: str, template_dir: Path) -> str:
    template = _read_template(template_dir / "template.html")
    values = {
        "TAG": html.escape(tag),
        "STYLE": _read_template(template_dir / "style.css"),
        "SCRIPT": _read_template(template_dir / "filter.js"),
        "COUNT": f"{len(terms)} of {len(terms)} terms",
        "LETTERS": _letters(terms),
        "ARTICLES": _articles(terms, index, tag),
    }
    return _fill(template, values)


def _fill(template: str, values: dict[str, str]) -> str:
    names = set(PLACEHOLDER.findall(template))
    if names != set(values):
        raise BuildError(f"template placeholders {sorted(names)} do not match {sorted(values)}")
    # One pass: substituted text is never scanned for placeholders again.
    return PLACEHOLDER.sub(lambda match: values[match.group(1)], template)


def _read_template(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BuildError(f"cannot read {path}") from exc


def _groups(terms: Sequence[Term]) -> list[tuple[str, list[Term]]]:
    groups: dict[str, list[Term]] = {}
    for term in terms:
        first = term.term[:1].upper()
        letter = first if first.isascii() and first.isalpha() else "#"
        groups.setdefault(letter, []).append(term)
    return sorted(groups.items(), key=lambda item: item[0])


def _group_anchor(letter: str) -> str:
    # Upper-case anchors cannot collide with term ids, which are lower-case.
    return "group-Other" if letter == "#" else f"group-{letter}"


def _letters(terms: Sequence[Term]) -> str:
    return "".join(
        f'<a href="#{_group_anchor(letter)}">{html.escape(letter)}</a>'
        for letter, _ in _groups(terms)
    )


def _articles(terms: Sequence[Term], index: Index, tag: str) -> str:
    by_id = {term.id: term for term in terms}
    sections: list[str] = []
    for letter, group in _groups(terms):
        items = "\n".join(_article(term, by_id, index, tag) for term in group)
        sections.append(
            f'<section class="group" id="{_group_anchor(letter)}">\n'
            f'<h2 class="group-title">{html.escape(letter)}</h2>\n{items}\n</section>'
        )
    return "\n".join(sections)


def _article(term: Term, by_id: dict[str, Term], index: Index, tag: str) -> str:
    esc = html.escape
    tid = esc(term.id)
    family = esc(term.family)
    search = esc(f"{term.term} {term.definition}".casefold())
    label = esc(FAMILY_LABELS.get(term.family, term.family))
    lines = [
        f'<article id="{tid}" class="term" data-family="{family}" data-search="{search}">',
        f'<h3 class="term-title"><a href="#{tid}">{esc(term.term)}</a></h3>',
        f'<p class="tag tag-{family}">{label}</p>',
        f'<p class="definition">{render_inline(term.definition)}</p>',
        f'<div class="example">{render_example(term.example)}</div>',
    ]
    if term.see:
        links = ", ".join(f'<a href="#{esc(see)}">{esc(by_id[see].term)}</a>' for see in term.see)
        lines.append(f'<p class="see">See also: {links}</p>')
    if term.standard is not None:
        standard = index.standards[term.standard.standard_id]
        url = esc(_standard_url(tag, standard.id, term.standard.anchor))
        lines.append(f'<p class="standard">Standard: <a href="{url}">{esc(standard.title)}</a></p>')
    lines.append("</article>")
    return "\n".join(lines)


def _write(path: Path, text: str) -> None:
    path.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    raise SystemExit(main())
