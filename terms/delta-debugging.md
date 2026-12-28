---
id: delta-debugging
term: Delta debugging
family: assurance
see: [shrinking, crash-bucket]
---
Definition: An automated search that repeatedly removes parts of a failing input and keeps each reduction that still reproduces the failure, ending at a locally minimal failing input.

Example: A 4,000-line SQL script crashes a parser. Delta debugging drops halves and then single lines while the crash persists, and ends with a 3-line script containing a bare SELECT FROM that still crashes.
