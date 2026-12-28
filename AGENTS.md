# Agent guide

- **Look up a term.** Open `terms/<id>.md`, or read `dist/terms.json` after `make build`.
- **Add or change a term.** Follow [Entry format](README.md#entry-format) exactly; it is the only place the size rules live. Run `make ci` before you finish.
- **Standards terms.** Never define a standards term differently from the standard. Change it upstream first in `hypertrial/standards`, release it, run `make sync-standards TAG=vX.Y.Z COMMIT=<full commit id>`, then update the handbook term. Do not edit `upstream/` by hand.
- **Side effects.**
  - `make setup` writes `.venv/` and uses the network.
  - `make build`, `make verify` and `make serve` write `dist/`; `make clean` removes it.
  - `make format` rewrites `scripts/*.py`.
  - `make sync-standards` uses the network and rewrites `upstream/`.
  - `make install-pre-push` changes git config (`core.hooksPath`). Run it only when asked.
  - `make check` and `make test` write only ignored caches.
- **Standards followed.** [Make](https://github.com/hypertrial/standards/blob/v1.0.0/standards/make.md), [documentation](https://github.com/hypertrial/standards/blob/v1.0.0/standards/documentation.md), [environments](https://github.com/hypertrial/standards/blob/v1.0.0/standards/environments.md), [continuous integration](https://github.com/hypertrial/standards/blob/v1.0.0/standards/continuous-integration.md), [release](https://github.com/hypertrial/standards/blob/v1.0.0/standards/release.md), [reporting](https://github.com/hypertrial/standards/blob/v1.0.0/standards/reporting.md).
- **Make.** Keep the twelve core targets. The extras are `serve`, `sync-standards` and `install-pre-push`. Document any new target in `make help` and the README mapping.
- **Reporting.** Report results as the [reporting standard](https://github.com/hypertrial/standards/blob/v1.0.0/standards/reporting.md) requires. A release has a record in `releases/<tag>.md`.
- **Scope.** Keep `scripts/` standard-library only at runtime. Dev tools stay pinned in `requirements-dev.txt`.
