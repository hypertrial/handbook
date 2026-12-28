---
id: deadlock
term: Deadlock
family: assurance
see: [data-race, liveness-property]
---
Definition: A state in which each process in a set waits for a resource held by another process in the set, so none of them can proceed.

Example: Thread A holds the lock on account 1 and waits for account 2, while thread B holds account 2 and waits for account 1. Neither proceeds, and ordering locks by account ID removes the cycle.
