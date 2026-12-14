"""Export the handbook's Markdown coverage table for agent and release use."""

import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parent.parent
FIELDS = ("ID", "Topic", "Depth", "Evidence", "Review", "Open gap")
DEPTHS = {"Covered", "Introductory", "Planned"}
REVIEWS = {"Agent reviewed", "Pending"}
PARSER = MarkdownIt("commonmark").enable("table")


def table_rows(text):
    rows = []
    cell = None
    for token in PARSER.parse(text):
        if token.type == "tr_open":
            row = []
        elif token.type in ("th_open", "td_open"):
            cell = ("", [])
        elif token.type == "inline" and cell is not None:
            children = token.children or []
            cell = (
                "".join(
                    child.content
                    for child in children
                    if child.type in ("text", "code_inline")
                ),
                [
                    child.attrGet("href")
                    for child in children
                    if child.type == "link_open"
                ],
            )
        elif token.type in ("th_close", "td_close"):
            row.append(cell)
            cell = None
        elif token.type == "tr_close":
            rows.append(row)
    return rows


def local_reference(link, page, root):
    parsed = urlsplit(link)
    if parsed.scheme or parsed.netloc or parsed.query:
        raise ValueError(f"coverage link must refer to the handbook: {link}")
    target = (
        (page.parent / unquote(parsed.path)).resolve()
        if parsed.path
        else page.resolve()
    )
    if not target.is_relative_to(root) or not target.is_file():
        raise ValueError(f"missing or out-of-scope coverage target: {link}")
    reference = target.relative_to(root).as_posix()
    return f"{reference}#{parsed.fragment}" if parsed.fragment else reference


def export_coverage(page, root):
    root = root.resolve()
    rows = table_rows(page.read_text(encoding="utf-8"))
    if not rows or tuple(text for text, _ in rows[0]) != FIELDS:
        raise ValueError("invalid coverage table header")
    topics = []
    seen = set()
    for row in rows[1:]:
        if len(row) != len(FIELDS):
            raise ValueError("invalid coverage row width")
        (
            (identifier, _),
            (topic, links),
            (depth, _),
            (_, evidence),
            (review, _),
            (gap, _),
        ) = row
        if (
            not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", identifier)
            or identifier in seen
            or len(links) != 1
            or not topic
            or not gap
            or depth not in DEPTHS
            or review not in REVIEWS
        ):
            raise ValueError(f"invalid coverage row: {identifier}")
        seen.add(identifier)
        topics.append(
            {
                "id": identifier,
                "topic": topic,
                "depth": depth,
                "page": local_reference(links[0], page, root),
                "evidence": [local_reference(link, page, root) for link in evidence],
                "review": review,
                "open_gap": gap,
            }
        )
    if not topics:
        raise ValueError("coverage table has no topics")
    return {"schema_version": 1, "topics": topics}


if __name__ == "__main__":
    print(
        json.dumps(
            export_coverage(ROOT / "guide" / "coverage.md", ROOT),
            indent=2,
            ensure_ascii=False,
        )
    )
