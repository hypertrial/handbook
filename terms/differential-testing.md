---
id: differential-testing
term: Differential testing
family: assurance
see: [metamorphic-testing, oracle]
---
Definition: A testing method that runs the same inputs through two or more implementations expected to agree, and reports each input on which their outputs differ.

Example: A new tax engine and a legacy engine compute 10,000 invoices from one input file. The run flags invoice 4471, where the new engine gives 19.99 tax and the legacy engine gives 20.00, for a reviewer to judge which is correct.
