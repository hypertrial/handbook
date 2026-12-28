"""Static layout shared by the three Hypertrial Labs resources."""

from html import escape
from pathlib import Path
from shutil import copyfile

SITES = {"handbook": "Handbook", "standards": "Standards", "anki": "Anki"}
LABS = "https://www.hypertrial.ai/"


def page(
    site: str,
    title: str,
    description: str,
    path: str,
    body: str,
    version: str = "v1.0.0",
    extra_head: str = "",
) -> str:
    """Render a trusted HTML body with escaped page metadata."""
    origin = f"https://{site}.hypertrial.ai"
    links = []
    for key, label in SITES.items():
        href = "/" if key == site else f"https://{key}.hypertrial.ai/"
        current = ' aria-current="true"' if key == site else ""
        links.append(f'<a href="{href}"{current}>{label}</a>')
    source = ""
    if site != "anki":
        source = f'<a href="https://github.com/hypertrial/{site}">Source</a>'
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
{extra_head}
</head>
<body>
<a href="#main" class="ht-skip">Skip to Content</a>
<header class="ht-header">
<div class="wrap">
<a class="ht-brand" href="{LABS}">
<img width="30" height="30" alt="" src="/assets/hypertrial-mark.svg">Hypertrial Labs</a>
<nav aria-label="Resources">{"".join(links)}</nav>
</div>
</header>
<main id="main" class="wrap" tabindex="-1">
{body}
</main>
<footer class="ht-footer">
<div class="wrap">
<div><a href="{LABS}">Hypertrial Labs</a>
<a href="/{escape(version)}/">{SITES[site]} {escape(version)}</a>{source}</div>
<nav aria-label="Social profiles"><a href="https://github.com/hypertrial">GitHub</a>
<a href="https://www.linkedin.com/company/hypertrialai">LinkedIn</a>
<a href="https://x.com/hypertrialai">X</a></nav>
</div>
</footer>
</body>
</html>
"""


def copy_assets(out: Path, site: str) -> None:
    """Copy only reviewed assets and create a useful static error page."""
    target = out / "assets"
    target.mkdir(parents=True, exist_ok=True)
    for name in (
        "base.css",
        "plex.woff2",
        "ibm-plex-sans-OFL.txt",
        "favicon.svg",
        "apple-touch-icon.png",
        "hypertrial-mark.svg",
        "og-hypertrial.png",
    ):
        copyfile(Path(__file__).parent / "assets" / name, target / name)
    body = (
        '<h1>Page Not Found</h1><p class="lede">This address may have changed.</p>'
        f'<a class="button" href="/">Go to {SITES[site]}</a>'
    )
    (out / "404.html").write_text(
        page(site, "Page Not Found", "Return to the resource index.", "/404.html", body),
        encoding="utf-8",
    )
