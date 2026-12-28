---
id: runtime-monitor
term: Runtime monitor
family: assurance
see: [runtime-assertion, safety-property]
---
Definition: A component that observes execution events as they occur and checks them against a formal property, reporting a violation at the moment it happens.

Example: A monitor for "every lock is released within 5 seconds" consumes the service's event stream and, using a timer, flags thread 7 at the instant lock L9 has been held for 5 seconds. The monitor proves nothing about behavior it does not observe.
