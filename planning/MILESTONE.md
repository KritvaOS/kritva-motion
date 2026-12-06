# Milestones: kritva-motion

Source: kritva-program `v2/planning/milestones.json` (generated plan; edit it there, not here). Dates are proposed targets, not approved (program decision PD-001). A milestone closes only through an approved COMPLETION_RECORD.md.

| ID | Program milestone | Proposed target | Outcome |
|---|---|---|---|
| V2-M0-MOTION-001 | V2-M0 FOUNDATION | 2026-11-08 | Repository governance baseline merged: acceptance criteria, CI checks, CODEOWNERS, AGENTS.md. |
| V2-M1-MOTION-001 | V2-M1 STUDIO | 2026-12-31 | Motion command and state contract (task 001) reviewed and tagged v0.1.0. |
| V2-M2-MOTION-001 | V2-M2 BUILD & ARTIFACT | 2027-02-15 | Command and configuration validation, limit enforcement and admission-time and joint-state fault-path tests pass as a software-only reference validator, with the `make test-unit` gate and a conformance manifest. The integration and regression gates and the runtime lifecycle, termination and fault state machine are separate, later work. |
| V2-M2-MOTION-002 | V2-M2 BUILD & ARTIFACT | 2027-02-15 | Software-only Motion lifecycle, termination, stop-preemption and fault state machine conforms to the Motion contract v0.1.0-draft through deterministic reference tests, with no backend, store or physical behaviour. |
| V2-M2-MOTION-003 | V2-M2 BUILD & ARTIFACT | 2027-02-15 | Software-only Motion configuration activation, idempotent submission, command history, feedback status and event stream semantics conform to the Motion contract v0.1.0-draft through deterministic reference tests, with no persistent storage, transport, backend or physical behaviour. |
| V2-M2-MOTION-004 | V2-M2 BUILD & ARTIFACT | 2027-02-15 | Software-only Motion execution backend interface, scripted deterministic S1 simulator, runtime driver and integration and regression gates conform to the Motion contract v0.1.0-draft (section 17) through deterministic reference tests, with no real actuator, transport, firmware or physical behaviour. |
| V2-M5-MOTION-001 | V2-M5 EXECUTION | 2027-07-16 | Motion commands validated against a simulated actuator interface. |
| V2-M8-MOTION-001 | V2-M8 PRODUCTION | 2027-10-14 | Release and security review complete. |

The V2-M1 outcome above is copied from the program. The contract carries an annotated v0.1.0 PREVIEW tag (D-190), not a release; see MILESTONE_STATUS.md. Dates follow the program file at the time of this edit and change only there.
