---
id: regression-test
term: Regression test
family: assurance
see: [fault, test-adequacy]
---
Definition: A test written for a fixed defect that fails on the defective version and passes on the fixed version, guarding against the defect returning.

Example: After a bug applied a coupon discount twice, a test with coupon DISC10 on a 100.00 cart asserts the charge is 90.00, not 80.00. The test fails on the previous release and passes on the fixed one.
