---
id: test-double
term: Test double
family: assurance
see: [unit-test, fixture]
---
Definition: A stand-in for a real dependency in a test, such as a stub, mock, fake or spy, whose behavior the test controls or observes.

Example: A test replaces the payment gateway client with a stub that returns "declined" for the test card ending in 0002. The test then asserts the order status is payment_failed, with no network call made.
