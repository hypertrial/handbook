# Quality requirements and design review

← [Handbook index](../index.md)

## Summary and when to use

Turn quality needs into measurable conditions and review whether the proposed design can meet them. Use this at architecture changes, dependency selection, and whenever expected workloads or operating conditions change.

## Workflow

1. Identify functional behavior and relevant quality attributes such as performance, reliability, security, usability, and maintainability. State the environment, workload, measurement method, and target for each claim.
2. Draw system boundaries, data flows, trust boundaries, interfaces, and failure modes. Record decisions, alternatives, and assumptions about third-party components.
3. Review capacity, dependencies, error handling, recoverability, and operational observability against scenarios. Trace risks to requirements and planned checks.
4. Review findings with the design owner and affected stakeholders. Assign each unresolved issue an owner and revisit date. Link the resulting decisions to the [assurance case](assurance-cases.md).

## Worked example

For hypothetical requirement R1, the owner changes the pending-job limit from two to three. A design review identifies a persistent store and concurrent submitters as boundaries absent from a single-process queue. The team specifies an atomic capacity check and records a separate latency target under an agreed workload. It plans concurrent integration tests with a known request history and a load test against that target. Until those checks run, the design record contains planned evidence only.

## Evidence limits

A design review can identify omissions within its participants' experience. A test at a specified workload provides observations for that workload and environment. Neither establishes results for all deployments or future conditions. Record platform, data, workload, oracle, and configuration in the [report template](../../templates/assurance-report.md).

## References

[ISO/IEC 25010:2023 public overview](https://www.iso.org/standard/78176.html) describes a product quality model. The full standard may be subject to access restrictions. [SWEBOK Guide v4.0a](https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf) provides software engineering knowledge areas including architecture and quality. The workflow above is illustrative and does not establish conformity to either source.
