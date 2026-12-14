"""Check local Markdown destinations, GitHub heading anchors, and guide indexing."""

from collections import Counter
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
PARSER = MarkdownIt("commonmark").enable("table")


def tokens(path):
    return PARSER.parse(path.read_text(encoding="utf-8"))


def inline_text(children):
    return "".join(
        token.content
        for token in children or []
        if token.type in ("text", "code_inline")
    )


def anchors(path):
    counts: Counter[str] = Counter()
    headings = set()
    explicit = set()
    parsed = tokens(path)
    for i, token in enumerate(parsed):
        if token.type == "heading_open":
            title = inline_text(parsed[i + 1].children).lower()
            slug = "".join(c for c in title if c.isalnum() or c in " _-").replace(
                " ", "-"
            )
            candidate = slug
            while candidate in headings:
                counts[slug] += 1
                candidate = f"{slug}-{counts[slug]}"
            headings.add(candidate)
        html_tokens = (
            [token]
            if token.type == "html_block"
            else [
                child for child in token.children or [] if child.type == "html_inline"
            ]
        )
        for html in html_tokens:
            explicit.update(
                re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)["\']', html.content)
            )
    return headings | explicit


def links(path):
    for token in tokens(path):
        if token.children:
            for child in token.children:
                if child.type in ("link_open", "image"):
                    yield child.attrGet("href" if child.type == "link_open" else "src")


def check_links(root, files):
    errors = []
    for source in files:
        if not source.exists():
            errors.append(f"Missing file: {source}")
            continue
        for link in links(source):
            parsed = urlsplit(link)
            if parsed.scheme or parsed.netloc:
                continue
            target = (
                (source.parent / unquote(parsed.path)).resolve()
                if parsed.path
                else source.resolve()
            )
            if not target.is_relative_to(root):
                errors.append(
                    f"{source.relative_to(root)}: link leaves handbook {link}"
                )
                continue
            if target.is_dir():
                target = target / "README.md"
            if not target.exists():
                errors.append(f"{source.relative_to(root)}: missing {link}")
            elif (
                parsed.fragment
                and target.suffix.lower() == ".md"
                and unquote(parsed.fragment) not in anchors(target)
            ):
                errors.append(f"{source.relative_to(root)}: missing anchor {link}")
    return errors


def check(root):
    root = root.resolve()
    files = [root / "README.md", root / "AGENTS.md", root / "CONTRIBUTING.md"]
    for folder in ("guide", "templates", "examples"):
        files.extend(sorted((root / folder).rglob("*.md")))
    errors = check_links(root, files)
    index = root / "guide/index.md"
    if index.exists():
        indexed = {
            (index.parent / unquote(urlsplit(link).path)).resolve()
            for link in links(index)
            if urlsplit(link).path
        }
        for chapter in sorted((root / "guide").rglob("*.md")):
            if chapter.name in ("index.md", "references.md"):
                continue
            if chapter.resolve() not in indexed:
                errors.append(
                    f"guide/index.md: missing chapter {chapter.relative_to(root)}"
                )
    return errors


if __name__ == "__main__":
    failures = check(ROOT)
    if failures:
        print("\n".join(failures), file=sys.stderr)
        sys.exit(1)
    print("Local Markdown links, anchors, and guide index passed.")
