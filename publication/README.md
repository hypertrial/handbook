# Verify a website release

Run the repository checks in the root README first. Build the public files
with `python3 publication/build.py` in the project environment. This must be
the last build before the browser checks, since other build targets may use
the same output directory.

Run the browser checks for every website release before merging.

```sh
cd publication/shared/browser
npm ci --ignore-scripts
npx playwright install chromium webkit
npm test
```

Setup downloads packages and browser binaries. The tests use Node 24 and serve
only local files from `dist/site` through Playwright. Check both browser engines,
six screen widths, doubled text size, keyboard access, axe and the primary
reader task. The checks cover Handbook filter reset and forced-color focus in
Chromium, Standards search recovery and short screens, browsing all three sites
without JavaScript, and matching Anki download links.
In the Handbook repository, also run `node publication/test_filter.cjs` from
the repository root to check legacy links and mobile filter recovery.

Review the public file list and preview before merging. Failures
block release. Recheck links, HTTPS, file digests and downloads in production.

The three resource repositories share the same files in `publication/shared`.
Standards owns the canonical copy. From its root, run
`python3 publication/sync_shared.py --sync ../handbook ../anki-cards`
after reviewing the edits. This writes the shared files, checker and
content hashes. Check with `python3 publication/sync_shared.py ../handbook ../anki-cards`.
Review extra files manually. Each repository checks its own copy in `make check`.
Ignore installed packages, browser output and caches. Keep the IBM Plex Sans
licence with the font and the Labs mark.

## Shared navigation and articles

Edit the common template in Standards, then synchronize the other repositories.
In `shared/layout.py`, `resource_nav` renders the same sidebar on all three sites.
Getting started links to Overview. Browse links to the complete index, followed
by collapsible topics in Standards and letters in Handbook and Anki. Reference
links to Resources and Release history in the selected edition. The shared
`browse_group` opens only the current page’s group by default. The mobile
drawer uses the same navigation, with search in the toolbar.

Keep filters, family links, downloads and instructions in the article.
Each site's `publication/build.py` supplies the article. `resource_overview`
renders the title, introduction, Getting started, Browse, Reference and
Versions and attribution. Put the primary deck download in Getting started.
Use `family_index` and `browse_index` for the term and card directories.
Keep the family controls specific to each resource. Handbook supports
multiple filters and Anki links to a separate page per family. Standards
highlights All standards while the overview’s topic index is active.

Use `reference_grid` for overview links. Set the download name to `None`
for normal navigation, an empty string for the original filename or a
filename for a renamed download. Keep deck import and update instructions
below that grid. Use `shared/heading_names.py` for web titles in navigation,
articles and search. Keep the underlying release data unchanged.

Use `resource_detail` for standards, terms and cards. The title, links to
the index, group and edition, introduction and previous/next navigation
share one layout. Pass adjacent pages in sidebar order for the selected
edition. Use `example_section` for term and card examples. The card keeps
its definition and example inside the answer disclosure. Put approved
cross-site links in `related_resources` immediately before the pager.
Omit the section when there are no compatible destinations. Edit common
styles in `shared/assets/docs.css`.

The shared `page_outline` generates the
desktop and mobile links from each article’s `h2` headings at build time.
Give each heading a unique ID, or put it first in a section or div with an ID.
The Handbook outline follows the visible letters when filtering. Anki answer
links open the card. Check that Copy page link preserves fragments and that
only Standards and Handbook link to their public repositories.

## Review the sites together

Use the approved publication snapshots and keep the existing release files
unchanged. Build each repository with its own environment. The default Handbook
build uses approved Anki links from `publication/anki-releases.json`. For a
candidate deck only, build Handbook with `HYPERTRIAL_PREVIEW=1 python3 publication/build.py`
after checking the candidate deck against its approved release data. This selects
`publication/anki-preview.json` without changing production approvals.
From Standards run `python3 publication/preview.py`. Open the three loopback
origins on ports 8310, 8311 and 8312. This serves generated files, maps resource
links to the local sites and keeps production canonical metadata. The deployed
origin checks must also be tested on their actual hosts.

Compare the sidebar, article and On this page outline at desktop and mobile
widths. Check the current and versioned overviews. Follow a Standards topic,
open the Handbook glossary at `/browse/`, filter by family, then reset and
reload. Try `/v1.0.0/#verification` and `/#group-V` with and without JavaScript.
Check the Anki download, browse `/cards/` and follow Answer from the outline.

Search in each site, then choose All Resources. Check the labels, search retry
with a missing site, mobile navigation and the round trip from a versioned
Handbook bookmark to a card and back. Compare previews at the same revisions
reviewed for release. Keep the three public domains and existing index formats.
Each site exposes an additional `/resources-search/v1.json` for cross-site
search. The versioned equivalent serves local search on older pages.

## Release order and recovery

Record production deployment IDs and review all three previews together.
Verify new search destinations before making them available to other origins.
Stage the index headers and routes with existing destinations first. Promote
Standards, then Handbook, then Anki. Retain approved links for unchanged
releases. Withhold new deck links until the matching cards are live and verified. Verify each
promotion over HTTPS, including CORS with both approved origins and an unrelated
origin. The latest search index must return the requesting sibling origin for
the two supported sites. For any other origin, expect the index site's own
origin in the response, never a wildcard. Versioned search indexes always use
the site's own origin. Keep preview credentials and hosts out of production configuration.

Before enabling a card link, compare the pinned Handbook commit and terms
digest against Anki's `publication/releases.json`, check each published
versioned card and verify the package checksum. Add the matching release
record to Handbook's `publication/anki-releases.json` and rebuild without
the preview flag. Review that candidate and retest the links before promotion.
If a check fails, stop. Withdraw affected search entries and inbound links
first. Preserve paths used by cached results and old bookmarks when restoring
the last good deployments. Repeat the link, download and digest checks.
