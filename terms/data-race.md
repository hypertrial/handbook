---
id: data-race
term: Data race
family: assurance
see: [deadlock, linearizability]
---
Definition: Two accesses to the same memory location by different threads, at least one a write, that no synchronization or happens-before relation orders.

Example: Two threads run counter = counter + 1 on a shared integer with no lock, and both read 5 before either writes, so the final value is 6, not 7. A race condition can occur without a data race, such as two processes that check for a file and then create it.
