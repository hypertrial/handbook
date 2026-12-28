"""Static layout shared by the three Hypertrial Labs resources."""

from datetime import date
from html import escape
from pathlib import Path
from shutil import copyfile

SITES = {"handbook": "Handbook", "standards": "Standards", "anki": "Anki"}
LABS = "https://www.hypertrial.ai/"


HERE = Path(__file__).parent
EXTERNAL = 'target="_blank" rel="noopener noreferrer"'
GRAPHIC = (HERE / "assurance.svg").read_text(encoding="utf-8")
GITHUB_ICON = (HERE / "github.svg").read_text(encoding="utf-8")


def hero(
    title: str,
    description: str,
    primary_label: str,
    primary_href: str,
    secondary_label: str,
    secondary_href: str,
) -> str:
    """Match the Labs homepage, with calls to action specific to this resource."""
    download = " download" if primary_href.endswith(".apkg") else ""
    external = f" {EXTERNAL}" if secondary_href.startswith("https://") else ""
    return f"""<div class="lab-hero">
<section class="wrap home-grid" aria-labelledby="hero-heading">
<div class="hero-copy">
<h1 id="hero-heading">{escape(title)}</h1>
<p>{escape(description)}</p>
<div class="hero-actions">
<a class="button" href="{escape(primary_href)}"{download}>{escape(primary_label)}</a>
<a href="{escape(secondary_href)}"{external}>{escape(secondary_label)}</a>
</div>
</div>
{GRAPHIC}
</section>
</div>"""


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
<a href="{LABS}#method">How We Work</a>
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


def page(
    site: str,
    title: str,
    description: str,
    path: str,
    body: str,
    version: str = "v1.0.0",
    extra_head: str = "",
    hero: str = "",
) -> str:
    """Render a trusted HTML body with escaped page metadata."""
    origin = f"https://{site}.hypertrial.ai"
    links = []
    for key, label in SITES.items():
        href = "/" if key == site else f"https://{key}.hypertrial.ai/"
        current = ' aria-current="true"' if key == site else ""
        links.append(f'<a href="{href}"{current}>{label}</a>')
    source = ""
    if not hero and site in ("handbook", "standards"):
        source = f'<a href="https://github.com/hypertrial/{site}" {EXTERNAL}>View on GitHub</a>'
    robots = (
        '<meta name="robots" content="noindex,follow">'
        if (path.startswith(f"/{version}/") or path == "/404.html")
        and 'name="robots"' not in extra_head
        else ""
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
{extra_head}
</head>
<body>
{HEADER}
<main id="main" tabindex="-1">
{hero}
<div class="resource-bar">
<div class="wrap">
<nav aria-label="Resources">{"".join(links)}</nav>
<div class="resource-links">{source}
<a href="/{escape(version)}/" aria-label="{SITES[site]} {escape(version)}">
<span class="version-name">{SITES[site]}</span> {escape(version)}</a></div>
</div>
</div>
<div class="wrap">
{body}
</div>
</main>
{footer()}
</body>
</html>
"""


def copy_assets(out: Path, site: str) -> None:
    """Copy only reviewed assets and create a useful static error page."""
    target = out / "assets"
    target.mkdir(parents=True, exist_ok=True)
    for name in (
        "base.css",
        "navigation.js",
        "plex.woff2",
        "ibm-plex-sans-OFL.txt",
        "favicon.svg",
        "apple-touch-icon.png",
        "hypertrial-mark.svg",
        "og-hypertrial.png",
    ):
        copyfile(Path(__file__).parent / "assets" / name, target / name)
    body = (
        '<section class="lab-section"><h1>Page Not Found</h1>'
        '<p class="lede">This address may have changed.</p>'
        f'<a class="button" href="/">Go to {SITES[site]}</a></section>'
    )
    (out / "404.html").write_text(
        page(site, "Page Not Found", "Return to the resource index.", "/404.html", body),
        encoding="utf-8",
    )
