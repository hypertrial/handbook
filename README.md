# Hypertrial Handbook

**v1.0.0** · [Site](https://hypertrial.github.io/handbook/) · [Changes](CHANGELOG.md) · [Release record](releases/v1.0.0.md) · [Agent guide](AGENTS.md)

A glossary of the terms Hypertrial repositories use: one definition and one example for each term.

Owner: Hypertrial Labs. Maintainer: Matt Faltyn. This applies to every document here.

## Families

- **Assurance**: assurance and verification vocabulary.
- **Data**: data engineering assurance terms.
- **Standards**: terms defined by Hypertrial Standards. Each links to the standard that defines it.

## Entry format

Each term is one file, `terms/<id>.md`:

```
---
id: gate
term: Gate
family: standards
see: [core-target]
standard: make#terms
---
Definition: One sentence, at most 30 words.

Example: At most 60 words of prose, or at most 30 words plus one fenced code block of 1 to 8 lines.
```

- `id` is the file name. `see` lists up to four existing ids.
- `standard` is required for the standards family. Its anchor must equal the anchor upstream gives the term.
- The definition is one sentence. Abbreviations such as `e.g.` do not end it.
- A fence is ``` or ~~~. Prose may follow the code block; it counts toward the 30-word limit.

## Standards come first

This repository is downstream of [Hypertrial Standards v1.0.0](https://github.com/hypertrial/standards/tree/v1.0.0). If a handbook definition and a standard disagree, the standard wins. Change the standard first, release it, then update the handbook.

`upstream/standards.json` is a vendored copy of the release index. `upstream/standards.lock` records the repository, tag, commit and SHA-256 of that file. `make sync-standards TAG=v1.0.0 COMMIT=<full commit id>` refreshes both. `make validate` fails if the digest does not match.

Downstream consumers read `terms.json`: the copy on the site, <https://hypertrial.github.io/handbook/terms.json>, and the copy attached to each release. Its top level is `{schema, version, standards, site, terms}`.

## Environment

macOS or Linux, POSIX `sh`, GNU Make 3.81 or later, Python 3.12 or later. The network is needed only for `make setup` and `make sync-standards`. `ruff` and `mypy` are pinned in `requirements-dev.txt`.

## Gate

Run `make help` for targets. There is no hosted CI gate. `make ci` runs locally; the versioned pre-push hook in `.githooks` runs it before each push after `make install-pre-push`. The Pages workflow reruns `make ci` before a manual deployment. Pages must be set to "GitHub Actions" in the repository settings.

## What `make verify` claims

Every term meets the entry contract and resolves against the pinned standards. The build is deterministic: two builds of the same commit are byte-identical.

## Published paths

The overview links to the full glossary at `/browse/` and the versioned `/v1.0.0/browse/` path, with links for each family and a download of the release data. Readers can browse all terms by letter without JavaScript. Each term page includes its definition, example and adjacent terms. Related terms and compatible Standards or Anki links appear in separate sections when available. The On this page outline links to the headings on each page. With JavaScript enabled, use Search or press `/` to open the search dialog. Family filters above the glossary update the term list, letter links and outline. Reset filters restores all families. With JavaScript enabled, family links on the overview preselect a filter. Without JavaScript they open the complete glossary. Old term and letter bookmarks on the overview forward to the matching term or letter, with a link available when JavaScript is disabled. See the [website checks](publication/README.md).

- The approved website build is `python3 publication/build.py`. It writes `dist/site/` from the byte-verified release in `publication/releases/v1.0.0/terms.json`. The build reads no work-in-progress terms. `publication/shared/` contains the shared website shell and licensed assets.
- The current `terms.json` contract is retained at the root and `/v1.0.0/terms.json`. Its v1.0.0 bytes and old URLs are unchanged.
- The legacy Pages workflow is manual. Choose `original` to restore the v1.0.0 glossary from immutable commit `26e571c7cef0604c3a7c727878901cd51806e7a5`. The workflow rebuilds that commit in a separate checkout and verifies the released JSON digest. Choose `forward` after the new site is live to preserve fragments and serve the release JSON directly. `python3 publication/compat.py` builds that output in `dist/compat/`.
- Add the selected release, commit, counts and digest to `RELEASES` in `publication/build.py` through a reviewed change. Keep earlier release files and entries for their stable edition paths. The old compatibility feed remains the original v1.0.0 asset. Do not edit release JSON by hand.

## Evidence

Release decision records live in `releases/<tag>.md`.

## Make standard

We follow [Hypertrial Make v1.0.0](https://github.com/hypertrial/standards/blob/v1.0.0/standards/make.md).

| Make v1.0.0 | Handbook | Note |
| --- | --- | --- |
| `make`, `make help` | `help` | |
| `make setup` | `setup` | Installs the dev tools. `build`, `verify` and `serve` do not need it. |
| `make build` | `build` | Standard library only. |
| `make test` | `test` | Standard library `unittest`. |
| `make lint` | `lint` | |
| `make format` | `format` | Rewrites `scripts/` only. |
| `make format-check` | `format-check` | |
| `make typecheck` | `typecheck` | `scripts/` is the only typed source. |
| `make check` | `check` | Includes `validate`, which checks the real terms. |
| `make verify` | `verify` | Validation and reproducibility. No evidence is reused. |
| `make ci` | `ci` | Run locally by the pre-push hook and by Pages. |
| `make clean` | `clean` | Removes `dist/` only. |
| Extension | `serve` | Foreground preview on 127.0.0.1. |

Excluded: hosted CI. The workflow `.github/workflows/pages.yml` reruns `make ci` and deploys the selected legacy output on manual dispatch. There is no examples suite; `validate` and the real-repository unit test check the terms.

## Contributing

1. Edit `terms/<id>.md` and follow the entry format above.
2. Run `make ci`.
3. For a standards term, change the standard upstream first.

## License

Terms in `terms/` are [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Tooling and site code are [MIT](LICENSES/MIT.txt). See [LICENSE.md](LICENSE.md).
