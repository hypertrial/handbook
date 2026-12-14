# Usability and accessibility

[Handbook index](../index.md) · [Requirements validation](../core/requirements-validation.md) · [Quality and design](../core/quality-and-design.md)

Usability and accessibility assurance examines whether people can perceive, understand, navigate and complete intended tasks in their actual contexts. Use it when specifying and changing user journeys, interfaces, documentation and assistive technology support.

## Workflow

1. Identify users, tasks, environments and accessibility needs. Define measurable task outcomes and applicable accessibility criteria for each supported surface.
2. Inspect structure and semantics, keyboard paths, focus, labels, errors, contrast and responsive behavior. Use automated checks as one source of findings.
3. Exercise representative flows, including error recovery, in the supported browser configurations. Record the test oracle, versions and limitations.
4. Triage findings, assign owners, retest changes and retain evidence. Reassess when components, supported technology or content change.

Automated tools detect only the classes of issues they implement. Browser role locators, focus and text checks do not establish assistive-technology output or user experience.

## Worked case

The [queue form case](../../examples/accessibility-review/README.md) checks source structure, then exercises keyboard order, validation focus and feedback in Chromium and Firefox at two viewports. It includes deliberate label, focus, error and status faults. Use its report for the observed scope.

## Hypothetical example

For checkout build R, a planned test checks whether a scripted keyboard interaction completes payment in two named desktop browser versions. The oracle records focus sequence, labels and completion result for the documented journey. If the test passes, the release decision can use that bounded evidence. It assumes the payment provider in staging matches the production integration. Touch devices and other browser versions remain unexamined. Introduce a focus trap in a test fixture to check that the procedure detects it. No test was run here.

## References

- [W3C Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/), success criteria and conformance model.
- [W3C accessibility evaluation overview](https://www.w3.org/WAI/test-evaluate/), combining evaluation approaches.

- [W3C WCAG-EM 2.0](https://www.w3.org/TR/WCAG-EM/), evaluation scope, sampling, and reporting methodology.
