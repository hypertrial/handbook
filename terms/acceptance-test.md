---
id: acceptance-test
term: Acceptance test
family: assurance
see: [requirements-traceability, end-to-end-test]
---
Definition: A test that checks whether a system meets a stated acceptance criterion, judged from the perspective of its intended use or customer.

Example: The criterion "a 50,000-row CSV upload finishes in under 60 seconds" becomes a test that uploads the fixture file and asserts the job duration is below 60 seconds. Passing it supports that the criterion holds for this build.
