---
id: documented-equivalent
term: Documented equivalent
family: standards
see: [core-target, applicable-capability]
standard: make#terms
---
Definition: A project's own interface that meets a core contract in place of the named target, with its reason recorded.

Example: A Rust crate keeps its checks in `cargo xtask`. Its AGENTS.md maps `make test` to `cargo xtask test`, records that the crate's xtask owns test discovery, and lists each core contract the mapping covers.
