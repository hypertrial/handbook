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
four screen widths, doubled text size, keyboard access, axe and the primary
reader task. The checks cover Handbook filter reset and forced-color focus in
Chromium, Standards search recovery and short screens, browsing both sites
without JavaScript, and matching Anki download links.
Review the public file list and preview before merging. Failures
block release. Recheck links, HTTPS, file digests and downloads in production.

The three resource repositories share the same files in `publication/shared`.
Copy intentional changes across them and compare the files, excluding caches
and node_modules. The H mark and IBM Plex Sans font come from Hypertrial Labs.
The font license is included with the assets.
