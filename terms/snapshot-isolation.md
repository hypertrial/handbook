---
id: snapshot-isolation
term: Snapshot isolation
family: data
see: [acid, time-travel]
---
Definition: An isolation level where each transaction reads the committed data as of its start and aborts on a write-write conflict with a concurrent transaction that committed first.

Example: The invariant is A + B >= 0, with accounts A and B at 500 each. Two transactions each read a total of 1,000, see that it covers a 600 withdrawal, and withdraw 600 from different accounts. Both commit under snapshot isolation with no write-write conflict, leaving a total of -200.
