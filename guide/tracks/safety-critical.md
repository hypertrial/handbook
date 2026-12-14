# Safety-critical software

[Handbook index](../index.md) · [Requirements validation](../core/requirements-validation.md) · [Independent assurance](../core/independent-assurance.md)

Software safety assurance connects system hazards to controls, software behavior, evidence, and operational decisions. Use this track when software can contribute to harm through action, omission, timing, or interaction with its environment.

## Workflow

1. Define the system boundary, operational modes, affected people and equipment, and credible hazardous scenarios with system safety specialists.
2. Use hazard analysis, fault trees, failure mode analysis, or another justified method to identify contributing conditions. Include common causes, interfaces, human actions and off-nominal behavior.
3. Derive safety constraints and trace each to requirements, architecture, implementation, evidence, and responsible owners. Identify independence, timing, environmental, and hardware assumptions.
4. Assess each control with appropriate analysis, testing and independent review. Exercise failures and recovery at an appropriate integration level. Track unresolved hazards and control dependencies.
5. Review residual risk and acceptability with the authority responsible for the system. Reopen the case when a change affects hazards or controls. Follow applicable domain-specific standards and agreements.

## Hypothetical example

A system specification says a controller at revision R must enter a safe state within one second of losing a sensor signal. The planned evidence is timed integration testing on a representative rig with ten injected disconnects across the documented temperature range. Passing those cases supports the timing claim only for those observed configurations and the accuracy of the rig clock. Sensor miscalibration, power faults and combined failures remain separate obligations. The release decision remains pending until a system safety owner reviews those obligations. This example describes a proposed check, not a run.

## References

- [NASA-STD-8739.8B, Software Assurance and Software Safety Standard](https://standards.nasa.gov/standard/nasa/nasa-std-87398), scope and applicability to NASA software.
- [NASA Software Engineering Handbook, Software Safety Analysis](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695725/8.09%2B-%2BSoftware%2BSafety%2BAnalysis), hazard analysis and software contribution.

## Worked watchdog case

The [simulated watchdog](../../examples/safety-watchdog/README.md) traces sensor loss through a toy control, deadline, negative control, and deferred deployment decision. Its tests use a supplied simulated time. Hardware behavior needs separate evidence.

## Sector evidence maps

| Context | Source and scope | Examples of evidence to trace | Access and applicability |
|---|---|---|---|
| U.S. airborne software | [FAA AC 20-115D](https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1032046), 2017, describes an acceptable means for software aspects of certain approvals | Plans, requirements, implementation, verification and configuration records appropriate to the agreed approach | The AC is guidance and recognizes DO-178C and related supplements. The cited RTCA texts were not reviewed here and may require purchase. Applicable regulations and certification agreements govern the project. |
| U.S. device software | [FDA premarket submission guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/content-premarket-submissions-device-software-functions), June 2023, describes recommended submission documentation for device software functions | Device description, risk management, software design and verification records appropriate to the submission | The linked FDA public guidance is available. Referenced consensus standards were not reviewed here. Applicability depends on the device and submission. |

These maps orient a reader to sources. They are not a compliance assessment or a substitute for the governing authority's decisions.
