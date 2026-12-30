"""Static layout shared by the three Hypertrial Labs resources."""

from __future__ import annotations

import json
import re
from datetime import date
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from shutil import copyfile
from typing import Literal

SITES = {"handbook": "Handbook", "standards": "Standards", "anki": "Anki"}
LABS = "https://www.hypertrial.ai/"


HERE = Path(__file__).parent
EXTERNAL = 'target="_blank" rel="noopener noreferrer"'
GITHUB_ICON = (HERE / "github.svg").read_text(encoding="utf-8")


HEADER = f"""<a href="#main" class="ht-skip">Skip to Content</a>
<header class="ht-header">
<div class="wrap site-bar">
<a class="ht-brand" href="{LABS}" aria-label="Hypertrial Labs Home">
<img width="100" height="100" alt="" src="/assets/hypertrial-mark.svg">Hypertrial Labs</a>
<nav aria-label="Main Navigation">
<details name="main-navigation">
<summary>Research Labs</summary>
<div>
<a href="https://www.titanskies.com/" {EXTERNAL}>TitanSkies</a>
<a href="https://travelcanary.org/" {EXTERNAL}>TravelCanary</a>
</div>
</details>
<details name="main-navigation" class="resources-menu">
<summary>Resources</summary>
<div>
<a href="https://standards.hypertrial.ai/">Standards</a>
<a href="https://handbook.hypertrial.ai/">Handbook</a>
<a href="https://anki.hypertrial.ai/">Anki</a>
</div>
</details>
<a href="https://github.com/hypertrial" {EXTERNAL}>{GITHUB_ICON}GitHub</a>
</nav>
</div>
</header>"""


def footer() -> str:
    return f"""<footer class="ht-footer">
<div class="wrap">
<p>© <span>{date.today().year}</span> Hypertrial Labs</p>
<nav aria-label="Footer Navigation">
<ul>
<li><a href="https://github.com/hypertrial" {EXTERNAL}>GitHub</a></li>
<li><a href="https://www.linkedin.com/company/hypertrialai" {EXTERNAL}>LinkedIn</a></li>
<li><a href="https://x.com/hypertrialai" {EXTERNAL}>X</a></li>
</ul>
<ul>
<li><a href="mailto:matt@hypertrial.ai">Contact</a></li>
<li><a href="{LABS}privacy">Privacy</a></li>
<li><a href="{LABS}terms">Terms</a></li>
</ul>
</nav>
</div>
</footer>"""


def version_link(site: str, version: str) -> str:
    """Link directly to the selected edition, including on archived pages."""
    tag = escape(version)
    label = f"{SITES[site]} {tag}"
    return f'<a class="version-link" href="/{tag}/" aria-label="{label}">{label}</a>'


def write_search(root: Path, site: str, version: str, entries: list[dict]) -> None:
    """Write a self-contained, edition-specific index, separate from legacy feeds."""
    if not entries or len({item["id"] for item in entries}) != len(entries):
        raise ValueError("Empty or duplicate search entries")
    for item in entries:
        if (
            not re.fullmatch(r"/[A-Za-z0-9._/-]*(?:#[A-Za-z0-9._-]+)?", item["path"])
            or "//" in item["path"]
            or ".." in item["path"]
        ):
            raise ValueError(f"Invalid search path {item['path']}")
    data = {
        "schema": 1,
        "site": site,
        "version": version,
        "count": len(entries),
        "entries": entries,
    }
    dest = root / "resources-search" / "v1.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


ICONS = {
    "standards": "M4 3h16v18H4zM8 8h8M8 12h8M8 16h5",
    "handbook": "M12 6Q7 3 2 5v15q5-2 10 1 5-3 10-1V5q-5-2-10 1v15",
    "anki": "M6 8h16v13H6zM2 16V3h16",
}


def tabs(site: str) -> str:
    links = []
    for key, icon in ICONS.items():
        active = ' aria-current="page"' if site == key else ""
        text = "Anki Deck" if key == "anki" else SITES[key]
        links.append(
            f'<a href="https://{key}.hypertrial.ai/" data-site="{key}"{active}>'
            f'<svg aria-hidden="true" viewBox="0 0 24 24"><path d="{icon}"/></svg>{text}</a>'
        )
    return (
        '<div class="doc-band"><nav class="wrap" aria-label="Resources">'
        + "".join(links)
        + "</nav></div>"
    )


TITLES = {
    "standards": "Engineering Standards",
    "handbook": "Hypertrial Handbook",
    "anki": "Anki Deck",
}


def resource_overview(
    site: str,
    intro: str,
    getting_started: str,
    browse: str,
    reference: str,
    versions: str,
    *,
    before: str = "",
) -> str:
    """Use the same overview sections for every resource.

    The introduction is text. Section contents and legacy anchors are
    trusted markup from the resource's release renderer.
    """
    browse_title = "Browse by topic" if site == "standards" else "Browse by family"
    sections = [
        ("getting-started", "Getting started", getting_started),
        ("browse", browse_title, browse),
        ("reference", "Reference", reference),
        ("versions", "Versions and attribution", versions),
    ]
    body = f'{before}<h1 id="hero-heading">{TITLES[site]}</h1><p class="lede">{escape(intro)}</p>'
    for anchor, title, content in sections:
        body += f'<section id="{anchor}"><h2>{title}</h2>{content}</section>'
    return body


def _link_grid(links: list[tuple[str, str, str | None]]) -> str:
    """A download uses the original filename for '' or a supplied name. None navigates."""
    rows = []
    for label, url, filename in links:
        attr = ""
        if filename is not None:
            attr = f' download="{escape(filename)}"' if filename else " download"
        rows.append(f'<li><a href="{escape(url)}"{attr}>{escape(label)}</a></li>')
    return f'<ul class="index-list overview-list">{"".join(rows)}</ul>'


def reference_grid(intro: str, links: list[tuple[str, str, str | None]]) -> str:
    """Reference starts with an introduction followed by links in reading order."""
    return f"<p>{escape(intro)}</p>" + _link_grid(links)


def related_resources(links: list[tuple[str, str]], *, anchor: str = "") -> str:
    """Only include destinations approved for this edition. Keep old fragment targets."""
    if not links:
        return ""
    legacy = f' id="{escape(anchor)}"' if anchor else ""
    grid = _link_grid([(label, url, None) for label, url in links])
    return f'<section{legacy}><h2 id="related-resources">Related resources</h2>{grid}</section>'


def family_index(kind: Literal["terms", "cards"], families: list[tuple[str, str, int]]) -> str:
    """Render the complete index and its filtered views in the overview grid."""
    links = "".join(
        f'<li><a href="{escape(url)}">{escape(label)} ({count})</a></li>'
        for label, url, count in families
    )
    return f'<ul class="index-list overview-list" aria-label="Browse {kind}">{links}</ul>'


def browse_index(
    title: str,
    intro: str,
    controls: str,
    groups: list[tuple[str, str, str]],
    *,
    empty: str = "",
) -> str:
    """Keep the jump links and lists in the same order, preserving legacy anchors."""
    letters = []
    sections = []
    for label, anchor, items in groups:
        key, text = escape(anchor), escape(label)
        letters.append(f'<a href="#{key}">{text}</a>')
        sections.append(
            f'<section data-index-group id="{key}"><h2>{text}</h2>'
            f'<ul class="index-list browse-list">{items}</ul></section>'
        )
    return (
        f'<h1 id="top" tabindex="-1">{escape(title)}</h1><p class="lede">{escape(intro)}</p>'
        f'{controls}<h2 id="browse-letters">Browse by letter</h2>{empty}'
        f'<nav class="letters" aria-label="Jump to letter">{" ".join(letters)}</nav>'
        + "".join(sections)
    )


def example_section(rendered: str) -> str:
    example = rendered.replace("<pre>", '<pre tabindex="0" aria-label="Code Example">')
    return f'<h2 id="example">Example</h2><div class="example">{example}</div>'


def resource_detail(
    heading: str,
    metadata: str,
    intro: str,
    content: str,
    previous: tuple[str, str] | None,
    following: tuple[str, str] | None,
    *,
    kind: Literal["standard", "term", "card"],
    credit: str = "",
) -> str:
    """Use trusted article HTML and plain (label, URL) pairs from the selected edition."""

    def neighbor(item: tuple[str, str] | None, direction: str) -> str:
        if item is None:
            return "<span></span>"
        label, url = map(escape, item)
        text = f"← {label}" if direction == "Previous" else f"{label} →"
        return f'<a href="{url}" aria-label="{direction} {kind}: {label}">{text}</a>'

    attribution = f'<p class="doc-credit">{credit}</p>' if credit else ""
    return (
        f'{heading}<p class="doc-meta">{metadata}</p><p class="lede">{intro}</p>'
        f'{content}<nav class="pager" aria-label="Adjacent {kind}s">'
        f"{neighbor(previous, 'Previous')}{neighbor(following, 'Next')}</nav>{attribution}"
    )


class _Headings(HTMLParser):
    """Collect h2 text and its own anchor or that of its enclosing section."""

    def __init__(self) -> None:
        super().__init__()
        self.entries: dict[str, str] = {}
        self.wrapper: str | None = None
        self.anchor: str | None = None
        self.text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        identifier = dict(attrs).get("id")
        if tag == "h2":
            self.anchor = identifier or self.wrapper
            if not self.anchor or self.anchor in self.entries:
                raise ValueError(f"Missing or duplicate outline anchor: {self.anchor!r}")
            self.text.clear()
        # An existing section ID applies only to its opening heading.
        self.wrapper = identifier if tag in ("section", "div") else None

    def handle_data(self, data: str) -> None:
        if data.strip():
            self.wrapper = None
        if self.anchor:
            self.text.append(data)

    def handle_endtag(self, tag: str) -> None:
        self.wrapper = None
        if tag == "h2" and self.anchor:
            label = " ".join("".join(self.text).split())
            if not label:
                raise ValueError(f"Empty outline heading: {self.anchor!r}")
            self.entries[self.anchor] = label
            self.anchor = None


def page_outline(body: str) -> str:
    """Build the same static links for the desktop rail and mobile menu."""
    headings = _Headings()
    headings.feed(body)
    headings.close()
    return "".join(
        f'<a href="#{escape(anchor)}">{escape(title)}</a>'
        for anchor, title in headings.entries.items()
    )


def resource_nav(
    prefix: str,
    groups: str,
    *,
    index_path: str,
    index_label: str,
    home: bool = False,
    index_active: Literal["page", "location"] | None = None,
) -> str:
    """Keep resource-specific filters and actions outside the navigation."""
    base = escape(prefix)
    current_home = ' aria-current="page"' if home else ""
    current_index = f' aria-current="{index_active}"' if index_active else ""
    return (
        f'<b>Getting started</b><a href="{base}/"{current_home}>Overview</a>'
        f'<b>Browse</b><a href="{base}{escape(index_path)}"{current_index}>'
        f"{escape(index_label)}</a>"
        f'{groups}<b>Reference</b><a href="{base}/#reference">Resources</a>'
        f'<a href="{base}/#versions">Release history</a>'
    )


def browse_group(title: str, links: str, *, active: bool, alphabetical: bool = False) -> str:
    """Open the group containing the current page, including without JavaScript."""
    kind = "letter" if alphabetical else "topic"
    opened = " open" if active else ""
    return f"<details data-{kind}-group{opened}><summary>{escape(title)}</summary>{links}</details>"


def alphabet_nav(items: list[tuple[str, str, bool]]) -> str:
    """Group sorted term or card links and reveal the current entry's letter."""
    groups: dict[str, list[str]] = {}
    selected = ""
    for label, link, current in items:
        first = label[:1].upper()
        key = first if first.isascii() and first.isalpha() else "Other"
        groups.setdefault(key, []).append(link)
        if current:
            selected = key
    return "".join(
        browse_group(key, "".join(links), active=key == selected, alphabetical=True)
        for key, links in groups.items()
    )


def reader(
    site: str,
    path: str,
    body: str,
    version: str,
    latest: str,
    editions: dict[str, str | None],
    sidebar: str,
) -> str:
    label = "Handbook" if site == "handbook" else TITLES[site]
    archive = latest != version
    prefix = f"/{version}" if path.startswith(f"/{version}/") else ""
    latest_path = editions[latest]
    current = latest_path.removeprefix("/" + latest) if latest_path else "/"
    notice = ""
    if archive:
        action = (
            "Read the latest edition"
            if latest_path
            else "Topic unavailable in latest edition. Open overview"
        )
        notice = (
            f'<p class="example">You are reading {version}. '
            f'<a href="{escape(current)}">{action}</a></p>'
        )
    options = []
    for tag, url in editions.items():
        suffix = " (Latest)" if tag == latest else ""
        if not url:
            suffix += " · Overview only"
        options.append(f'<a href="{escape(url or "/" + tag + "/")}">{escape(tag + suffix)}</a>')
    outline = page_outline(body)
    toc = f'<nav aria-label="On this page">{outline}</nav>' if outline else ""
    mobile_outline = (
        f'<details class="sections"><summary>On this page</summary>{toc}</details>' if toc else ""
    )
    source = (
        f'<a href="https://github.com/hypertrial/{site}" {EXTERNAL}>View on GitHub ↗&#xFE0E;</a>'
        if site in ("standards", "handbook")
        else ""
    )
    search = f"""<button type="button" data-search hidden aria-label="Search {label}">
<svg aria-hidden="true" viewBox="0 0 20 20"><circle cx="8" cy="8" r="6"/>
<path d="M13 13l5 5"/></svg>
Search <span>{SITES[site].lower()}</span><kbd>/</kbd></button>"""
    return f"""{tabs(site)}
<div class="wrap doc-grid">
<div class="doc-tools">
<noscript><a href="#resource-menu">Menu</a></noscript>
<button type="button" id="open-menu" aria-haspopup="dialog" hidden>☰ Menu</button>
{mobile_outline}{search}
</div>
<dialog id="drawer" aria-label="Browse {label}"></dialog>
<aside class="doc-side" id="resource-menu" aria-label="{label} navigation">
<div class="doc-title">
<button type="button" id="close-menu" hidden>Close ×</button>
<a class="doc-name" href="{prefix}/">{label}</a>
</div>
<details class="editions"><summary>{version}{"" if archive else " (Latest)"}</summary>
{"".join(options)}</details>
{search}
<nav class="doc-nav" aria-label="Browse {label}">{sidebar}</nav>
</aside>
<article class="doc-content">{notice}{body}</article>
<aside class="doc-outline" aria-label="Page tools">
{"<b>On this page</b>" + toc if toc else ""}
<div class="page-links"><button id="copy-link" type="button" aria-live="polite" hidden>
Copy page link</button>{source}</div>
</aside>
</div>
<dialog id="doc-search" data-resource="{site}" data-prefix="{prefix}"
 data-version="{version}" aria-label="Search resources">
<form method="dialog"><input autofocus id="doc-query" type="search"
 placeholder="Search {label}" aria-label="Search query" autocomplete="off">
<button type="submit" aria-label="Close search">Close ×</button></form>
<div class="scopes"><button aria-pressed="true">{label}</button>
<button aria-pressed="false">All Resources · Latest</button></div>
<p role="status" id="doc-status"></p>
<button id="retry-search" type="button" hidden>Try again</button>
<div id="doc-results"></div>
</dialog>"""


def page(
    site: str,
    title: str,
    description: str,
    path: str,
    body: str,
    version: str = "v1.0.0",
    extra_head: str = "",
    sidebar: str = "",
    editions: dict[str, str | None] | None = None,
    latest: str = "v1.0.0",
) -> str:
    """Render a trusted HTML body with escaped page metadata."""
    origin = f"https://{site}.hypertrial.ai"
    robots = (
        '<meta name="robots" content="noindex,follow">'
        if (path.startswith(f"/{version}/") or path == "/404.html")
        and 'name="robots"' not in extra_head
        else ""
    )
    content = (
        reader(site, path, body, version, latest, editions, sidebar)
        if editions
        else f'{tabs(site)}<div class="wrap">{body}</div>'
    )
    heading = escape(title) + " | Hypertrial Labs"
    canonical = escape(origin + path)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{heading}</title>
<meta name="description" content="{escape(description)}">
<meta name="theme-color" content="#1e1e44">
{robots}
<link rel="canonical" href="{canonical}">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{heading}">
<meta property="og:type" content="website">
<meta property="og:description" content="{escape(description)}">
<meta property="og:image" content="{origin}/assets/og-hypertrial.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/base.css">
<script src="/assets/navigation.js" defer></script>
<link rel="stylesheet" href="/assets/docs.css">
<script src="/assets/docs.js" defer></script>
{extra_head}
</head>
<body>
{HEADER}
<main id="main" tabindex="-1">
{content}
</main>
{footer()}
</body>
</html>
"""


def copy_assets(out: Path, site: str, version: str) -> None:
    """Copy only reviewed assets and create a useful static error page."""
    target = out / "assets"
    target.mkdir(parents=True, exist_ok=True)
    for name in (
        "base.css",
        "navigation.js",
        "docs.css",
        "docs.js",
        "plex.woff2",
        "ibm-plex-sans-OFL.txt",
        "favicon.svg",
        "apple-touch-icon.png",
        "hypertrial-mark.svg",
        "og-hypertrial.png",
    ):
        copyfile(Path(__file__).parent / "assets" / name, target / name)
    source = ""
    if site in ("handbook", "standards"):
        source = f' · <a href="https://github.com/hypertrial/{site}" {EXTERNAL}>View on GitHub</a>'
    body = (
        '<section class="lab-section"><h1>Page Not Found</h1>'
        '<p class="lede">This address may have changed.</p>'
        f"<p>{version_link(site, version)}{source}</p>"
        f'<a class="button" href="/">Go to {SITES[site]}</a></section>'
    )
    (out / "404.html").write_text(
        page(
            site,
            "Page Not Found",
            "Return to the resource index.",
            "/404.html",
            body,
            version=version,
        ),
        encoding="utf-8",
    )
