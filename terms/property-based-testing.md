---
id: property-based-testing
term: Property-based testing
family: assurance
see: [generator, shrinking]
---
Definition: A testing method that states a general property of a function and checks it against many generated inputs, rather than a fixed list of expected outputs.

Example: The property decode(encode(s)) == s is checked on 1,000 random Unicode strings per run, with strings capped at 200 characters. The run report gives those 1,000 cases and the 200-character limit.
