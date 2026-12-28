---
id: crash-bucket
term: Crash bucket
family: assurance
see: [fuzzing, delta-debugging]
---
Definition: A group of crashing inputs that share a stack-trace signature or root-cause key, so that many crashes are triaged as one defect.

Example: A campaign produces 1,850 crashes, which the triage tool groups into 7 buckets by the top three stack frames. Each bucket gets one minimized reproducer, instead of 1,850 separate reports.
