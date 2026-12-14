# References

← [AGENTS.md](../AGENTS.md)

This guide condenses a syllabus synthesized from the eight sources below. The sequence and the guide's wording are an original synthesis. The references include course materials, standards, tool documentation, and research papers.

## Sources

| Source | Main contribution |
|---|---|
| **CMU 15-414: Bug Catching** ([schedule](https://www.cs.cmu.edu/~15414/schedule.html)) | Contracts, program logics, automated reasoning, proof certificates, temporal logic, model checking |
| **Software Foundations** ([site](https://softwarefoundations.cis.upenn.edu/)) | Logic, semantics, type systems, verified algorithms, property-based testing, C verification, separation logic, security |
| **ETH Zurich: Program Verification** | SMT solvers, verifier construction, modular verification, heap reasoning, permissions, concurrency |
| **University of Minnesota: Software Testing and Automation** (Coursera specialization, four courses) | Testing fundamentals, black-box and white-box testing, automated analysis, web/mobile testing |
| **The Fuzzing Book** ([site](https://www.fuzzingbook.org/)) | Random, mutation-based, grammar-based, symbolic, and domain-specific fuzzing; reduction; campaign management |
| **MIT 6.102: Software Construction** | Specifications, testing, abstraction, representation invariants, static checking, concurrency |
| **LMU Munich: Interactive Theorem Proving** ([course page](https://www.tcs.ifi.lmu.de/teaching/courses-ss-2026/interactive-theorem-proving)) | Lean 4, dependent types, interactive proof, functional programming, semantics, formalized mathematics |
| **Cornell: Software Foundations lectures** | Video lectures accompanying *Software Foundations* Volume 1 (overlapping material is covered once here) |

Notes:
- *Software Foundations* has seven volumes: Logical Foundations, Programming Language Foundations, Verified Functional Algorithms, QuickChick, Verifiable C, Separation Logic Foundations, and Security Foundations.
- **Proof-assistant tracks:** Lean 4 (LMU) and Rocq/Coq (*Software Foundations*, Cornell) cover the same concepts, but their proof scripts are not interchangeable. QuickChick and VST are Rocq-specific.
- LMU's metaprogramming and denotational-semantics chapters are enrichment, not required for its 2026 exams ([hitchhiker's guide](https://github.com/blanchette/interactive_theorem_proving_2026/blob/main/hitchhikers_guide_2026_lmu_desktop.pdf)).

## Links by topic file

**[01 Claims and specifications](01-claims-and-specifications.md)**
- Minnesota, Introduction to Software Testing: https://www.coursera.org/learn/introduction-software-testing
- CMU 15-414, Contracts: https://www.cs.cmu.edu/~15414/lectures/02-contracts.pdf
- MIT 6.102, Abstraction functions and rep invariants: https://web.mit.edu/6.102/www/sp26/classes/07-abstraction-functions-rep-invariants/

**[02 Testing](02-testing.md)**
- Minnesota, Introduction to Software Testing: https://www.coursera.org/learn/introduction-software-testing
- Minnesota, Black-box and White-box Testing: https://www.coursera.org/learn/black-box-white-box-testing
- Software Foundations Vol. 4, QuickChick: https://softwarefoundations.cis.upenn.edu/qc-current/toc.html
- Minnesota, Web and Mobile Testing: https://www.coursera.org/learn/web-mobile-testing
- NASA, coverage and MC/DC in avionics guidance: https://ntrs.nasa.gov/api/citations/20230003766/downloads/On%20Test%20Coverage%20and%20Beyond.pdf
- Whalen et al., Observable Modified Condition/Decision Coverage, ICSE 2013: https://orbilu.uni.lu/handle/10993/10970

**[03 Fuzzing](03-fuzzing.md)**
- The Fuzzing Book, Greybox Fuzzing: https://www.fuzzingbook.org/html/GreyboxFuzzer.html
- The Fuzzing Book, Grammars: https://www.fuzzingbook.org/html/Grammars.html
- The Fuzzing Book, Reducing Failure-Inducing Inputs: https://www.fuzzingbook.org/html/Reducer.html

**[04 Logic, semantics, and types](04-logic-semantics-types.md)**
- Software Foundations Vol. 1, Logic: https://softwarefoundations.cis.upenn.edu/lf-current/Logic.html
- Software Foundations Vol. 1, Proof Objects: https://softwarefoundations.cis.upenn.edu/lf-current/ProofObjects.html
- Software Foundations Vol. 2, Program Equivalence: https://softwarefoundations.cis.upenn.edu/plf-current/Equiv.html
- Software Foundations Vol. 2, Types: https://softwarefoundations.cis.upenn.edu/plf-current/Types.html

**[05 Automated reasoning](05-automated-reasoning.md)**
- ETH Program Verification, SAT/SMT slides: https://ethz.ch/content/dam/ethz/special-interest/infk/chair-program-method/pm/documents/Education/Courses/SS2026/PV/slides/02-sat-smt-solutions.pdf
- The Fuzzing Book, Concolic Fuzzing: https://www.fuzzingbook.org/html/ConcolicFuzzer.html

**[06 Deductive verification](06-deductive-verification.md)**
- Software Foundations Vol. 2, Hoare Logic: https://softwarefoundations.cis.upenn.edu/plf-current/Hoare.html
- CMU 15-414, lecture 12: https://www.cs.cmu.edu/~15414/lectures/12-post.pdf
- Software Foundations Vol. 6, Separation Logic Foundations: https://softwarefoundations.cis.upenn.edu/slf-current/toc.html

**[07 Temporal, concurrent, certified](07-temporal-concurrent-certified.md)**
- CMU 15-414, LTL: https://www.cs.cmu.edu/~15414/lectures/18-ltl.pdf
- MIT 6.102, Concurrency: https://web.mit.edu/6.102/www/sp26/classes/14-concurrency/
- Software Foundations Vol. 3, Verified Functional Algorithms: https://softwarefoundations.cis.upenn.edu/vfa-current/toc.html
- Rust Reference, undefined behavior: https://doc.rust-lang.org/stable/reference/behavior-considered-undefined.html
- Rustonomicon, data races and safe Rust: https://doc.rust-lang.org/nomicon/races.html

**[08 Assurance and reporting](08-assurance-and-reporting.md)**
- Minnesota, Automated Analysis: https://www.coursera.org/learn/automated-analysis

**[09 Advanced topics](09-advanced-topics.md)**
- Software Foundations Vol. 5, Verifiable C: https://softwarefoundations.cis.upenn.edu/vc-current/toc.html
- Software Foundations Vol. 7, Security Foundations: https://softwarefoundations.cis.upenn.edu/secf-current/toc.html
- LMU, Interactive Theorem Proving: https://www.tcs.ifi.lmu.de/teaching/courses-ss-2026/interactive-theorem-proving
- LMU, hitchhiker's guide: https://github.com/blanchette/interactive_theorem_proving_2026/blob/main/hitchhikers_guide_2026_lmu_desktop.pdf
- Princeton, Verifiable C soundness scope: https://vst.cs.princeton.edu/veric/
- ETH, Prusti, Gobra, and Viper: https://www.pm.inf.ethz.ch/research/prusti.html · https://github.com/viperproject/gobra/blob/master/docs/tutorial.md · https://viper.ethz.ch/tutorial/
- Almeida et al., constant-time verification: https://www.usenix.org/conference/usenixsecurity16/technical-sessions/presentation/almeida
- SPECTECTOR, speculative noninterference: https://spectector.github.io/papers/spectector_SP2020.pdf
- LLVM, speculative load hardening design: https://llvm.org/docs/SpeculativeLoadHardening.html

## Lifecycle and specialist references

| Source | Scope used in this handbook |
|---|---|
| [IEEE Computer Society, SWEBOK v4.0a](https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf) | Coverage map for requirements, design, testing, operations, maintenance, configuration, quality, security, and engineering management |
| [ISO/IEC 25010:2023 public overview](https://www.iso.org/standard/78176.html) | Product quality framing. See the full standard for its exact model and terminology |
| [NASA-STD-8739.8B](https://standards.nasa.gov/standard/nasa/nasa-std-87398) | Lifecycle assurance, safety, and independent verification and validation in the NASA context |
| [NIST SP 800-218, SSDF v1.1](https://csrc.nist.gov/pubs/sp/800/218/final) | Secure development, artifact integrity, supplier communication, and vulnerability response |
| [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | Risk management for AI. See the track for evaluation boundaries |
| [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Web accessibility success criteria and conformance scope |

Use the source edition that applies to the artifact and decision. The handbook offers engineering guidance. An applicable standard, contract, or authority determines formal obligations.
