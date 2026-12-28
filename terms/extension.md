---
id: extension
term: Extension
family: standards
see: [core-target, gate]
standard: make#terms
---
Definition: An optional target outside the twelve core contracts, such as `make dev`.

Example: A web app's Makefile adds `make dev`, which runs `make setup` first, serves on port 8000 in the foreground and exits nonzero if the server fails to start. `make ci` never calls it, so the gate passes without a running server.
