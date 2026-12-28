---
id: invalidation-trigger
term: Invalidation trigger
family: standards
see: [invalidating-change, reopening-trigger]
standard: evidence-records#terms
---
Definition: A change named in the project's rules, such as a dependency update, a changed contract or an altered data snapshot, that makes an evidence record invalid.

Example: The project's rules name a pyarrow version change as an invalidation trigger. When pyarrow moves from 17.0.0 to 18.0.0, every evidence record that cites 17.0.0 is marked invalid and cannot be reused.
