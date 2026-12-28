---
id: immutable-tag
term: Immutable tag
family: standards
see: [upstream-pin, breaking-change]
standard: version-control#terms
---
Definition: A published release tag of full version form that is never moved, deleted or re-pointed.

Example: Tag v1.2.0 points to 4b7e1d0c9a2f58e6b3d1a04c7f9e2d8a51c36b07 and has been published. A later fix ships as v1.2.1, because moving v1.2.0 to a new commit would change what every pin to that tag means.
