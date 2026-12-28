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

Run `make help` for targets. There is no hosted CI gate. `make ci` runs locally; the versioned pre-push hook in `.githooks` runs it before each push after `make install-pre-push`. The Pages workflow reruns `make ci` before it deploys. Pages must be set to "GitHub Actions" in the repository settings.

## What `make verify` claims

Every term meets the entry contract and resolves against the pinned standards. The build is deterministic: two builds of the same commit are byte-identical.

## Published paths

- Site: <https://hypertrial.github.io/handbook/>, deployed from `main`.
- `terms.json`: on the site and as a release asset.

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

Excluded: hosted CI. The only workflow, `.github/workflows/pages.yml`, reruns `make ci` and deploys the site. There is no examples suite; `validate` and the real-repository unit test check the terms.

## Contributing

1. Edit `terms/<id>.md` and follow the entry format above.
2. Run `make ci`.
3. For a standards term, change the standard upstream first.

## License

Terms in `terms/` are [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Tooling and site code are [MIT](LICENSES/MIT.txt). See [LICENSE.md](LICENSE.md).
