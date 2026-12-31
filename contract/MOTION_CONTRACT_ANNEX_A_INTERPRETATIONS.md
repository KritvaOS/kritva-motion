# Motion Contract Annex A: interpretations mapped to conformance IDs

Status: DRAFT, part of contract revision 12 (added in revision 7 for audit finding KCI-MOTION-05, kritva-motion issue 81). Revision 12 marks the entries of section 4, conflicts 1 to 4, as replaced, and makes I-41 and I-38 (conflicts 5 and 6) normative, because the implementation now follows the clauses in all six. Revision 11 maps I-4, I-18, I-42 and I-46 to the four conformance IDs whose tests KOS-MOTION-007 PR-05 wrote. Revision 8 moved I-45 and I-46 into section 2 and records the Owner's decisions of 2026-12-31 in sections 4 and 5. Merging the pull request that adds revision 8 records the draft; it does not approve the contract. Owner decision of 2026-12-22 for the preparation of this annex: "Prepare the Motion interpretation annex without changing approved clauses."

Normative effect: section 2 is normative through the Authority line of [MOTION_CONTRACT.md](MOTION_CONTRACT.md) (DRAFT revision 11) where the numbered clauses are silent, except the replaced and the deferred entries, which are not normative. Replaced: the entries of section 4, conflicts 1 to 4, which the Owner decided on 2026-12-31 in favour of the clauses and which the implementation no longer follows since task KOS-MOTION-007; this annex keeps them as the record of the earlier reading. Deferred: the entries of section 2 listed in section 5 (no conformance ID exercises them), until a contract revision settles their semantics and conformance coverage. Each replaced or deferred entry says so in its detail entry. An entry with coverage Partial is normative only in the part its detail entry gives as "Normative part"; its "Informative part" (an internal design property or a name) and its "Deferred part" (observable behaviour that no conformance ID exercises) are not normative. No entry, whatever its coverage, is normative beyond what the plan defines for its conformance IDs and their tests assert. A replacement or a deferral takes nothing away from a numbered clause that states the same. A deferred entry or part keeps the standing its task record gives it: the implementation's reading, accepted in `tasks/KOS-MOTION-003/REVIEW.md`, `tasks/KOS-MOTION-004/REVIEW.md` or `tasks/KOS-MOTION-005/REVIEW.md`, and not contract text. The coverage notes and sections 3 and 5 to 7 are information only.

What this annex changes: no numbered clause of `contract/MOTION_CONTRACT.md`, no code in [ERROR_CODES.md](ERROR_CODES.md), and nothing in [CONFORMANCE_TEST_PLAN.md](CONFORMANCE_TEST_PLAN.md), the schemas, the conformance manifest or the task records. It quotes each interpretation as its task record states it and adds no requirement beyond those quotations.

Precedence: where this annex and a contract clause appear to conflict, the contract clause governs. Every apparent conflict found while writing this annex is listed in section 4 for the Owner; none is resolved here.

Software evidence only. A passing conformance test is never physical or safety validation (contract 2.2).

Scope: the task records hold 47 interpretation entries numbered I-1 to I-46. I-36 is used twice: in `tasks/KOS-MOTION-003/LIFECYCLE.md` and in `tasks/KOS-MOTION-005/STORES.md` (section 6). The audit finding and the Owner decision of 2026-12-22 named I-1 to I-44. On 2026-12-31 the Owner decided that I-45 and I-46 (KOS-MOTION-004, already present at the audited commit) join them and that both uses of I-36 stay as recorded, so section 2 maps all 47 entries.

Check: `tests/gate/test_interpretation_annex.py`, run by `make test-unit`, fails when an interpretation in the task records is missing here or listed twice, a source line or quotation no longer matches, a conformance ID cited here is not in the plan or not IN_SCOPE in the manifest, a proposed ID is already taken, the gap list in section 5 disagrees with the coverage column, or a named test does not exist.

## 1. How to read this annex

- ID and Task: the interpretation number and the task record that defines it. The pair is unique; the number alone is not (I-36).
- Source: file and line of the definition on main when this annex was written.
- Contract clauses: the sections of `contract/MOTION_CONTRACT.md` the interpretation reads, as its text or its context names them.
- Conformance IDs: IDs of `contract/CONFORMANCE_TEST_PLAN.md` whose manifest test exercises the interpretation. Every one is IN_SCOPE in `tests/manifest/conformance_manifest.json`.
- Coverage:
  - Exercised: the listed conformance tests assert the behaviour the interpretation defines.
  - Partial: the listed conformance tests assert part of it; the detail entry separates the normative part from the informative and deferred parts, and names any other test that covers those. A statement is in the normative part only when the plan text of the cited ID names the behaviour and the ID's manifest test asserts the statement; the plan text is quoted under it so that the two can be compared. A property that a test only checks in passing, and that the plan does not define for its ID, is deferred.
  - Cited only: a conformance ID's manifest note cites the interpretation, but its test does not exercise it.
  - None: no conformance ID exercises it.
  - Superseded: a scoping statement of an earlier task that a later task replaced; it maps to the ID it scoped.
  - Replaced: the implementation no longer follows the entry, because a contract clause governs (section 4) and a later task changed the code; the listed conformance IDs check the clause that replaced it, not the entry.

## 2. Interpretations I-1 to I-46

| ID | Task | Source | Contract clauses | Conformance IDs | Coverage |
|---|---|---|---|---|---|
| I-1 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:179` | none (names only) | — | None |
| I-2 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:180` | 8.4 | CT-LC-05 | Partial |
| I-3 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:181` | 7.8, 12.2 | CT-ARB-04 | Partial |
| I-4 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:182` | 10.1, 10.3, 10.4, 12.2 | CT-TMO-12 | Partial |
| I-5 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:183` | 11.3, 12.2, 12.3 | CT-CMP-01 | Exercised |
| I-6 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:184` | 6.2 | CT-ARB-04, CT-ARB-10 | Exercised |
| I-7 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:185` | 10.6, 13.4 | CT-TMO-03 | Partial |
| I-8 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:186` | 7.3, 15 | CT-LC-05 | Superseded |
| I-9 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:187` | 7.2 | CT-TMO-07, CT-DET-01 | Exercised |
| I-10 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:188` | 5.4, 5.5, 7, 10, 13.5, 13.8, 14 | CT-FLT-18, CT-FB-06, CT-VAL-11, CT-DET-01 | Exercised |
| I-11 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:189` | 14.3, 14.4 | CT-EV-01 | Partial |
| I-12 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:190` | 10.1, 10.2, 17.2 | CT-FB-02, CT-FB-01 | Exercised |
| I-13 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:191` | 12.1, 12.2 | CT-CMP-01 | Exercised |
| I-14 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:192` | 7.5; ERROR_CODES section 2 | CT-LC-01, CT-LC-02 | Exercised |
| I-15 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:193` | 7.5, 7.6 | CT-LC-08 | Exercised |
| I-16 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:194` | 7.6, 10.5, 10.6 | CT-LC-07, CT-LC-08, CT-TMO-11 | Exercised |
| I-17 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:195` | 10.3, 10.4, 10.5 | CT-TMO-01, CT-TMO-02, CT-TMO-03, CT-TMO-06, CT-CMP-03 | Partial |
| I-18 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:196` | 10.6, 12.2 | CT-CMP-04 | Exercised |
| I-19 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:197` | 10.6, 13.2, 13.4 | CT-TMO-03, CT-TMO-11 | Exercised |
| I-20 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:198` | 6.2, 9.3, 10.6 | CT-ARB-03, CT-ARB-10, CT-ARB-11, CT-TMO-10 | Exercised |
| I-21 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:199` | 6.2, 7.8, 13.9 | CT-ARB-04, CT-ARB-09, CT-ARB-10, CT-FLT-14, CT-FLT-15, CT-FLT-17 | Partial |
| I-22 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:200` | 6.3, 9.1, 12.2 | CT-ARB-07, CT-ARB-13 | Exercised |
| I-23 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:201` | 9.5 | CT-ARB-15, CT-ARB-07 | Exercised |
| I-24 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:202` | 2.4, 6.2; ERROR_CODES section 2 | CT-ARB-16 | Replaced |
| I-25 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:203` | 2.4, 13.9 | CT-ARB-16, CT-FLT-16, CT-FLT-17 | Exercised |
| I-26 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:204` | 1.4, 13.3, 13.5, 13.6 | CT-TMO-03, CT-FLT-01, CT-FLT-02, CT-FLT-03, CT-FLT-22 | Exercised |
| I-27 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:205` | 13.6 | CT-FLT-10, CT-FLT-17, CT-FLT-21 | Partial |
| I-28 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:206` | 13.1, 13.4 | CT-FLT-01, CT-FLT-02 | Partial |
| I-29 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:207` | 13.4 | CT-FLT-01, CT-FLT-02, CT-FB-04, CT-FLT-15, CT-TMO-08 | Exercised |
| I-30 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:208` | 11.5, 13.8 | CT-FB-04, CT-FB-05, CT-FLT-09 | Exercised |
| I-31 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:209` | 13.3, 13.8 | CT-FLT-07, CT-FLT-09, CT-FLT-11 | Exercised |
| I-32 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:210` | 13.6, 13.9 | CT-FLT-02, CT-FLT-17, CT-FLT-21 | Exercised |
| I-33 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:211` | 13.4, 13.6 | CT-FLT-10, CT-FLT-11, CT-FLT-22 | Replaced |
| I-34 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:212` | 13.6 | CT-FLT-22 | Replaced |
| I-35 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:213` | 9.5, 13.4 | CT-FB-07 | Replaced |
| I-36 | KOS-MOTION-003 | `tasks/KOS-MOTION-003/LIFECYCLE.md:214` | 7.2, 7.5, 14.3 | CT-LC-01, CT-TMO-07, CT-DET-01 | Exercised |
| I-36 | KOS-MOTION-005 | `tasks/KOS-MOTION-005/STORES.md:127` | 3.3, 3.4, 11.5 | CT-CFG-04 | Replaced |
| I-37 | KOS-MOTION-005 | `tasks/KOS-MOTION-005/STORES.md:109` | 7.4 | CT-ID-01, CT-ID-02 | Partial |
| I-38 | KOS-MOTION-005 | `tasks/KOS-MOTION-005/STORES.md:113` | 7.3, 7.4, 15.1, 15.2 | CT-LC-05, CT-ID-04, CT-HIS-01 | Exercised |
| I-39 | KOS-MOTION-005 | `tasks/KOS-MOTION-005/STORES.md:117` | 1.4, 14.3, 14.4, 14.5 | CT-EV-03, CT-EV-05 | Partial |
| I-40 | KOS-MOTION-004 | `tasks/KOS-MOTION-004/BACKEND.md:119` | 17.2 | CT-BE-01 | Exercised |
| I-41 | KOS-MOTION-004 | `tasks/KOS-MOTION-004/BACKEND.md:120` | 17.3; ERROR_CODES section 2 | CT-BE-02 | Exercised |
| I-42 | KOS-MOTION-004 | `tasks/KOS-MOTION-004/BACKEND.md:121` | 17.7 | CT-BE-08 | Exercised |
| I-43 | KOS-MOTION-004 | `tasks/KOS-MOTION-004/BACKEND.md:122` | 17.4 | CT-BE-04 | Exercised |
| I-44 | KOS-MOTION-004 | `tasks/KOS-MOTION-004/BACKEND.md:123` | 17.4, 17.5 | CT-BE-07 | Exercised |
| I-45 | KOS-MOTION-004 | `tasks/KOS-MOTION-004/BACKEND.md:124` | 4.1, 17 | CT-BE-03 | Exercised |
| I-46 | KOS-MOTION-004 | `tasks/KOS-MOTION-004/BACKEND.md:125` | 13.4, 17.4 | CT-BE-09 | Partial |

### I-1 (KOS-MOTION-003)

Point: Names of the engine's functions and inputs

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 179:

> implementation names; semantics use only contract names and codes

- Contract clauses interpreted: none (names only)
- Conformance IDs: —
- Coverage: None. Not a behaviour: it says that the engine's functions and inputs have implementation names and that semantics use only contract names and codes. No conformance ID applies and none is proposed.
- Normative effect: none, deferred (section 5)

### I-2 (KOS-MOTION-003)

Point: Does the engine run admission?

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 180:

> it builds the `AdmissionContext` from its own state and calls the KOS-MOTION-002 `admit()` (no second copy of the rules); an accepted result creates the command

- Contract clauses interpreted: 8.4
- Conformance IDs: CT-LC-05
- Coverage: Partial. CT-LC-05 checks that a refused submission gets no `command_id` and no lifecycle. The test of CT-ARB-02 also gets `TARGET_BUSY` at admission step 11 through the engine, but the plan defines CT-ARB-02 for concurrent commands, so it is not evidence here. That the engine keeps no second copy of the admission rules is a design property that no conformance ID checks.
- Normative part: a refused submission gets no `command_id` and no lifecycle (CT-LC-05).
- Plan text of CT-LC-05: Rejected submissions have no `command_id` and no lifecycle, and appear in history
- Informative part: that the engine builds the `AdmissionContext` from its own state and calls the KOS-MOTION-002 `admit()`, with no second copy of the rules, is an internal design property.
- Deferred part: that an accepted result creates the command, and that a refused one returns the admission code and step through the engine. Clauses 7.1 and 8.4 still govern what they state.
- Other tests (not conformance IDs): `tests/lifecycle/test_lifecycle_control_behaviour.py::test_admission_refusals_create_no_command`

### I-3 (KOS-MOTION-003)

Point: What `RUNNING` means for `STOP`, `CANCEL`, `CLEAR_FAULT` (7.8 says they have the same public lifecycle)

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 181:

> `RUNNING` when the engine has issued the request that carries out the operation (termination request accepted, hold released, clearance applying) and `COMPLETED` on the confirmation of 12.2; `CLEAR_FAULT` applies atomically so it passes through `RUNNING` at the instant of application

- Contract clauses interpreted: 7.8, 12.2
- Conformance IDs: CT-ARB-04
- Coverage: Partial. CT-ARB-04 checks that a STOP is `COMPLETED` only on the backend confirmation. Its test also sees `RUNNING` in between, which the plan does not define for this ID. That `CLEAR_FAULT` passes through `RUNNING` at the instant of application is checked only by a test that is not a conformance ID. I-21 refines this point for STOP and CANCEL.
- Normative part: a `STOP` is `COMPLETED` only on the confirmation of 12.2, not on receipt (CT-ARB-04).
- Plan text of CT-ARB-04: `STOP` is not reported `COMPLETED` on receipt, only on backend confirmation
- Deferred part: when a `STOP` or a `CANCEL` is `RUNNING` (see I-21); `CLEAR_FAULT` passing through `RUNNING` at the instant of application, deferred together with I-33, which holds the detailed `CLEAR_FAULT` behaviour (section 4, conflict 1); and the "hold released" case.
- Other tests (not conformance IDs): `tests/lifecycle/test_lifecycle_faults_behaviour.py::test_a_fault_ends_a_pending_clear_fault_of_that_joint_only`

### I-4 (KOS-MOTION-003)

Point: Order at one clock reading

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 182:

> supplied backend inputs are applied first, then timer expiries (deadline, execution timeout, termination bound, duration, settling), then completion checks; an `execution_started` and a deadline at the same reading therefore starts the command

- Contract clauses interpreted: 10.1, 10.3, 10.4, 12.2
- Conformance IDs: CT-TMO-12
- Coverage: Partial. Since contract revision 11 (KOS-MOTION-007 PR-05) CT-TMO-12 checks that a start confirmation supplied at the reading where the deadline expires starts the command, and that the same reading with the expiry processed first starts the termination. No conformance ID checks the order of the timer passes among themselves or that completion checks come last.
- Normative part: at one clock reading, supplied backend inputs are applied before timer expiries, so a start confirmation and a deadline expiry at the same reading start the command (CT-TMO-12).
- Plan text of CT-TMO-12: At one clock reading, supplied backend inputs are applied before timer expiries, so a start confirmation and a deadline expiry at the same reading start the command
- Deferred part: the order of the timer expiries among themselves (deadline, execution timeout, termination bound, duration, settling) and that completion checks come after them.
- Other tests (not conformance IDs): `tests/lifecycle/test_lifecycle_timers.py::test_start_applied_before_a_tick_at_the_deadline_starts_the_command`; `tests/lifecycle/test_lifecycle_timers.py::test_tick_first_at_the_deadline_fails_the_command`

### I-5 (KOS-MOTION-003)

Point: Settling for `SET_POSITION` (12.2)

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 183:

> the window runs over consecutive valid fresh samples within `position_tolerance`; a sample outside tolerance, an invalid or stale sample, or a gap larger than `max_feedback_age_ms` restarts it; tolerance and duration come from supplied configuration

- Contract clauses interpreted: 11.3, 12.2, 12.3
- Conformance IDs: CT-CMP-01
- Coverage: Exercised. CT-CMP-01 checks completion after the settling window and a restart of the window on a sample outside tolerance, an invalid sample and a gap longer than `max_feedback_age_ms`.

### I-6 (KOS-MOTION-003)

Point: `STOP` with nothing active

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 184:

> the engine opens its own attempt with cause `STOP_REQUESTED` and the same bound, and completes on confirmation (6.2)

- Contract clauses interpreted: 6.2
- Conformance IDs: CT-ARB-04, CT-ARB-10
- Coverage: Exercised. Both IDs submit a STOP on a joint with nothing active; it opens its own attempt with cause `STOP_REQUESTED` and completes only on confirmation.

### I-7 (KOS-MOTION-003)

Point: A fault when the backend cannot accept a termination request

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 185:

> the command ends `FAILED(TERMINATION_UNCONFIRMED)` at the bound; the contract says request "if supported" (13.4) and is not explicit about the unsupported case

- Contract clauses interpreted: 10.6, 13.4
- Conformance IDs: CT-TMO-03
- Coverage: Partial. CT-TMO-03 checks that a termination without confirmation by the bound ends `FAILED(TERMINATION_UNCONFIRMED)`. The case where the backend cannot accept the termination request at all is checked only for a cancel, by a driver test that is not a conformance ID.
- Normative part: a termination that the backend does not confirm by the bound ends the command `FAILED(TERMINATION_UNCONFIRMED)` (CT-TMO-03).
- Plan text of CT-TMO-03: Unconfirmed termination within the bound gives `FAILED(TERMINATION_UNCONFIRMED)` and a faulted joint, never a "stopped" report
- Deferred part: the same outcome for a fault when the backend cannot accept a termination request at all, the case 13.4 is not explicit about.
- Other tests (not conformance IDs): `tests/runtime/test_driver.py::test_a_cancel_without_the_declared_capability_sends_nothing_and_the_bound_decides`

### I-8 (KOS-MOTION-003)

Point: CT-LC-05

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 186:

> stays DEFERRED: "appears in history" needs a store; only the no-`command_id` and no-lifecycle half could be tested, and a half is not reported as the ID

- Contract clauses interpreted: 7.3, 15
- Conformance IDs: CT-LC-05
- Coverage: Superseded. A KOS-MOTION-003 scoping statement. KOS-MOTION-005 later delivered the history half and CT-LC-05 is IN_SCOPE in the manifest (`test_history.TestHistoryConformance.test_CT_LC_05`). It defines no behaviour beyond CT-LC-05 itself.

### I-9 (KOS-MOTION-003)

Point: CT-TMO-07 "every fault-injection scenario"

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 187:

> means the scenario set defined and listed in PR-06, not every possible fault

- Contract clauses interpreted: 7.2
- Conformance IDs: CT-TMO-07, CT-DET-01
- Coverage: Exercised. The scenario set is `SCENARIOS` in `tests/lifecycle/scenario_support.py`, listed in `tasks/KOS-MOTION-003/LIFECYCLE.md` section 12; CT-TMO-07 and CT-DET-01 run every scenario in it.

### I-10 (KOS-MOTION-003)

Point: CT-FLT-18, CT-FB-06, CT-VAL-11, CT-DET-01 (manifest: DEFERRED for other reasons)

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 188:

> proposed as targets: FLT-18 only the runtime half (`SET_VELOCITY` never complete without evidence), FB-06 `is_current` computed by the engine, VAL-11 the dispatch request carries absolute position and signed velocity unchanged and a zero velocity is a `SET_VELOCITY`, DET-01 determinism under the injected clock. If the owner rejects one it stays DEFERRED with its current reason

- Contract clauses interpreted: 5.4, 5.5, 7, 10, 13.5, 13.8, 14
- Conformance IDs: CT-FLT-18, CT-FB-06, CT-VAL-11, CT-DET-01
- Coverage: Exercised. The four IDs it proposed as targets are IN_SCOPE in the manifest, each with its own test.

### I-11 (KOS-MOTION-003)

Point: Events

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 189:

> returned as ordered data without `event_id` or sequence number; publishing, numbering and delivery (14.3, 14.4) are KOS-MOTION-005

- Contract clauses interpreted: 14.3, 14.4
- Conformance IDs: CT-EV-01
- Coverage: Partial. CT-EV-01 checks the per-stream sequence numbers that the KOS-MOTION-005 publisher adds. Its test also checks that each `event_id` is unique, which the plan does not define for this ID. That the engine itself returns events without them is a design property that no test asserts.
- Normative part: a published event carries the next sequence number of its stream (CT-EV-01).
- Plan text of CT-EV-01: Sequence numbers increase by one per stream; gaps are detectable
- Informative part: that the engine returns events as ordered data without `event_id` and sequence number, and which task delivers publishing, are internal design properties.
- Deferred part: that a published event carries an `event_id`, as this entry implies it. Clause 14.3 states that it is unique and still governs.

### I-12 (KOS-MOTION-003)

Point: Feedback clock

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 190:

> freshness and settling use the engine's own monotonic receipt time only; the backend timestamp is recorded and never compared with it; `clock_unsynchronized` is true unless the backend declared its clock synchronized (an undeclared status fails closed) (PR-02)

- Contract clauses interpreted: 10.1, 10.2, 17.2
- Conformance IDs: CT-FB-02, CT-FB-01
- Coverage: Exercised. CT-FB-02 checks in the engine that both timestamps are recorded, that freshness follows the receipt time only and that an undeclared synchronization status is flagged. CT-FB-01 checks the receipt-time rule at admission.

### I-13 (KOS-MOTION-003)

Point: Samples before the confirmed start

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 191:

> a feedback sample received before `RUNNING` is not evidence for `SET_POSITION`; the settling window starts only from samples received while the command is `RUNNING` (PR-02)

- Contract clauses interpreted: 12.1, 12.2
- Conformance IDs: CT-CMP-01
- Coverage: Exercised. The last case of CT-CMP-01: samples received before the confirmed start do not complete the command.

### I-14 (KOS-MOTION-003)

Point: Reason codes on transitions

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 192:

> a transition into a terminal state needs a reason code of that state (ERROR_CODES section 2); a transition into a non-terminal state carries none; anything else raises `IllegalTransition` (PR-02)

- Contract clauses interpreted: 7.5; ERROR_CODES section 2
- Conformance IDs: CT-LC-01, CT-LC-02
- Coverage: Exercised. CT-LC-01 checks a reason code of its state on every terminal transition and none on the others; CT-LC-02 checks that every other pair raises `IllegalTransition` and changes nothing.

### I-15 (KOS-MOTION-003)

Point: When is a command "not dispatched" (7.6)?

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 193:

> `submit` issues the dispatch request and sets phase `DISPATCH_PENDING`, as in PR-02. `submit(..., defer_dispatch=True)` accepts the command without issuing it (phase `NONE`), and `dispatch(command_id)` issues it later. Only the engine's own record of "no dispatch issued" lets a cancellation complete without a backend termination (PR-03)

- Contract clauses interpreted: 7.5, 7.6
- Conformance IDs: CT-LC-08
- Coverage: Exercised. CT-LC-08 uses `defer_dispatch=True` and `dispatch(command_id)` to show that only the engine's own record of no dispatch lets a cancellation complete without a backend termination.

### I-16 (KOS-MOTION-003)

Point: Cancellation before the CANCEL and STOP commands exist

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 194:

> `terminate(command_id, cause)` with cause `CANCEL_REQUESTED` or `STOP_REQUESTED` is the engine-level entry for one `SET_POSITION` or `SET_VELOCITY` command; the `CANCEL` and `STOP` commands of PR-04 will call it. Not dispatched: `CANCELLED` at once, no backend request. Dispatched: phase `TERMINATING`, one request, the bound starts. Later causes only append to the record (PR-03)

- Contract clauses interpreted: 7.6, 10.5, 10.6
- Conformance IDs: CT-LC-07, CT-LC-08, CT-TMO-11
- Coverage: Exercised. These IDs drive `terminate(command_id, cause)` with `CANCEL_REQUESTED` and `STOP_REQUESTED` before and after dispatch, and check that later causes only append.

### I-17 (KOS-MOTION-003)

Point: Timers at one reading

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 195:

> a limit is reached when the elapsed monotonic time is at least the limit; the passes run deadline, execution timeout, termination bound, duration, over commands in acceptance order; backend inputs for the same reading must be applied by the caller before `tick` (so an `execution_started` or `termination_confirmed` at the limit wins). The deadline applies only until the start is confirmed and the execution timeout only from it (PR-03)

- Contract clauses interpreted: 10.3, 10.4, 10.5
- Conformance IDs: CT-TMO-01, CT-TMO-02, CT-TMO-03, CT-TMO-06, CT-CMP-03
- Coverage: Partial. These IDs check that each limit is reached when the elapsed monotonic time equals it, and that the deadline does not apply after the start. That the execution timeout counts from the confirmed start is seen only in the test of CT-TMO-06, which the plan defines for the clock. The acceptance order over commands and the caller's duty to apply backend inputs of the same reading before `tick` are checked only by tests that are not conformance IDs (see the proposal under I-4). No test was found that fails when the order of the timer passes changes.
- Normative part: a limit is reached when the elapsed monotonic time (CT-TMO-06) is at least the limit, for the deadline (CT-TMO-01), the execution timeout (CT-TMO-02), the termination bound (CT-TMO-03) and `duration_ms` (CT-CMP-03); the deadline applies only until the start is confirmed (CT-TMO-01).
- Plan text of CT-TMO-01: Deadline expiry before start gives `FAILED(DEADLINE_EXPIRED)`
- Plan text of CT-TMO-02: Execution timeout starts termination; confirmed termination gives `FAILED(EXECUTION_TIMEOUT)`
- Plan text of CT-TMO-03: Unconfirmed termination within the bound gives `FAILED(TERMINATION_UNCONFIRMED)` and a faulted joint, never a "stopped" report
- Plan text of CT-TMO-06: Durations use the monotonic clock: wall-clock steps do not alter timeouts
- Plan text of CT-CMP-03: `SET_VELOCITY` with duration completes at expiry; without duration remains active
- Deferred part: that the execution timeout applies only from the confirmed start (clause 10.4 states it and governs); the order of the timer passes, the acceptance order over commands, and the caller's duty to apply backend inputs of the same reading before `tick`, so that an input at the limit wins. I-4 states the same ordering; its part that applies supplied inputs before timer expiries is normative since contract revision 11.
- Other tests (not conformance IDs): `tests/lifecycle/test_lifecycle_timers.py::test_confirmation_at_the_bound_reading_wins_when_applied_before_the_tick`; `tests/lifecycle/test_lifecycle_timers.py::test_timer_passes_visit_commands_in_acceptance_order`

### I-18 (KOS-MOTION-003)

Point: A command with an outstanding termination

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 196:

> is not completed by `duration_ms` or by settling feedback: the attempt decides its end (the contract is silent; this keeps one cause of end per command) (PR-03)

- Contract clauses interpreted: 10.6, 12.2
- Conformance IDs: CT-CMP-04
- Coverage: Exercised. Since contract revision 11 (KOS-MOTION-007 PR-05) CT-CMP-04 gives a command with an outstanding termination settled in-tolerance feedback and an elapsed `duration_ms`, and checks that only the termination attempt ends it.
- Other tests (not conformance IDs): `tests/lifecycle/test_lifecycle_timers.py::test_nothing_completes_a_command_with_an_outstanding_termination`

### I-19 (KOS-MOTION-003)

Point: Unconfirmed termination fault

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 197:

> the joint gets a fault record with an engine-assigned `fault_id` (`fault-N`), health `FAULTED`, control `UNKNOWN`, a `JOINT_FAULT_RAISED` event, and keeps it until `CLEAR_FAULT` exists (PR-05); `termination_request_accepted` is recorded and never confirms; a timeout or deadline cause is appended once to an attempt already outstanding. A deadline and an execution timeout cannot both occur on one command in this version (the deadline stops at the start), so "the one recorded first" is tested on the cause-selection function

- Contract clauses interpreted: 10.6, 13.2, 13.4
- Conformance IDs: CT-TMO-03, CT-TMO-11
- Coverage: Exercised. CT-TMO-03 checks the fault record, `FAULTED`, `UNKNOWN` and `JOINT_FAULT_RAISED`; CT-TMO-11 checks "the one recorded first" on the cause-selection function, as the interpretation says.

### I-20 (KOS-MOTION-003)

Point: What a STOP follows

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 198:

> exactly one attempt on its joint: (1) an outstanding attempt (any command with a `PENDING` termination record): the STOP joins it, `STOP_REQUESTED` is appended, no second request, the bound is not restarted; (2) a dispatched movement or pending `HOLD` in the slot: the STOP starts the attempt with cause `STOP_REQUESTED`; a command never dispatched ends `CANCELLED(STOPPED)` at once and the STOP falls to (3); (3) nothing active: the STOP opens its own attempt in its own termination record (I-6), preceded by a `release_hold` request on a `HOLDING` joint. A STOP after a terminal outcome is a new attempt and never changes the earlier record (PR-04)

- Contract clauses interpreted: 6.2, 9.3, 10.6
- Conformance IDs: CT-ARB-03, CT-ARB-10, CT-ARB-11, CT-TMO-10
- Coverage: Exercised. Together these IDs cover the three cases: joining an outstanding attempt (CT-TMO-10), starting the attempt of an active or never-dispatched command (CT-ARB-03) and opening an own attempt, with a hold release first on a `HOLDING` joint (CT-ARB-10, CT-ARB-11).

### I-21 (KOS-MOTION-003)

Point: `RUNNING` for STOP and CANCEL (refines I-3)

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 199:

> they become `RUNNING` when the backend has accepted the attempt they follow (`termination_request_accepted`), and are `ACCEPTED` before; a STOP that owns its attempt has phase `TERMINATING`, one that follows another command's attempt and a CANCEL have phase `NONE`. CANCEL: `COMPLETED(CANCEL_EFFECTIVE)` when the target is `CANCELLED`, else `FAILED` with the target's reason. STOP: `COMPLETED(STOP_CONFIRMED)` when the attempt is `CONFIRMED` even if the target FAILED or the joint is `FAULTED`, `FAILED(TERMINATION_UNCONFIRMED)` when `UNCONFIRMED`. A confirmed STOP establishes `IDLE` from `ACTIVE`, `HOLDING` or `UNKNOWN` and never changes the health state or the fault records (6.2, 13.9) (PR-04)

- Contract clauses interpreted: 6.2, 7.8, 13.9
- Conformance IDs: CT-ARB-04, CT-ARB-09, CT-ARB-10, CT-FLT-14, CT-FLT-15, CT-FLT-17
- Coverage: Partial. These IDs check how a STOP ends, that it gives `IDLE` from `UNKNOWN` and hides no fault, and that a CANCEL fails with its target's reason. The tests of CT-ARB-03, CT-ARB-04, CT-ARB-11 and CT-TMO-10 also see when a STOP is `RUNNING`, its phase, `IDLE` from `ACTIVE` and `HOLDING`, and the end of a joined STOP, but the plan does not define those IDs for it. When a CANCEL becomes `RUNNING` and that it ends `COMPLETED(CANCEL_EFFECTIVE)` are checked only by tests that are not conformance IDs. No conformance ID checks phase `NONE` of a CANCEL or of a STOP that follows another command's attempt.
- Normative part: a `STOP` ends `COMPLETED(STOP_CONFIRMED)` only on the backend confirmation (CT-ARB-04), also when a fault is appended to its attempt and the target `FAILED` (CT-FLT-15); a `STOP` on an idle joint that is not confirmed by the bound ends `FAILED(TERMINATION_UNCONFIRMED)` (CT-ARB-10); a confirmed `STOP` establishes `IDLE` from `UNKNOWN` (CT-FLT-17) and does not change the fault records or the `FAULTED` health state (CT-ARB-09); a `CANCEL` whose target ends `FAILED` by a fault ends `FAILED` with the same reason (CT-FLT-14).
- Plan text of CT-ARB-04: `STOP` is not reported `COMPLETED` on receipt, only on backend confirmation
- Plan text of CT-ARB-09: `STOP` on a `FAULTED` joint is accepted best effort; completion does not clear or hide the fault
- Plan text of CT-ARB-10: `STOP` on an idle joint completes only on backend confirmation; no confirmation within the bound gives `FAILED(TERMINATION_UNCONFIRMED)` and control state `UNKNOWN`
- Plan text of CT-FLT-14: A fault during a pending `CANCEL`: target `FAILED` with the first fault code, the `CANCEL` command `FAILED` with the same reason, joint `FAULTED`, control state per confirmation
- Plan text of CT-FLT-15: A confirmed `STOP` stays `COMPLETED(STOP_CONFIRMED)` when a fault is appended to its attempt; the fault stays recorded
- Plan text of CT-FLT-17: Recovery path: confirmed `STOP` gives `IDLE`, then `CLEAR_FAULT`; without stop confirmation the joint stays `FAULTED` and `UNKNOWN` and `CLEAR_FAULT` is not an override
- Deferred part: when a `STOP` or a `CANCEL` becomes `RUNNING`; the phases of both; the end of a `STOP` that joined another command's attempt, apart from the fault case above; `IDLE` from `ACTIVE` or `HOLDING`; and `COMPLETED(CANCEL_EFFECTIVE)` as this entry states it. Clauses 6.2, 7.8 and 13.3 still govern what they state.
- Other tests (not conformance IDs): `tests/lifecycle/test_lifecycle_control_behaviour.py::test_cancel_of_a_dispatched_command_waits_for_the_backend`

### I-22 (KOS-MOTION-003)

Point: `HOLD`

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 200:

> accepted like a movement command (slot, deadline, timeout, `defer_dispatch`), dispatched as a `request_hold` request; `execution_started` makes it `RUNNING` and leaves the joint control state alone; the backend input `hold_confirmed` completes it `COMPLETED(HOLD_ENGAGED)` and sets `HOLDING`, also for a repeated `HOLD` on a `HOLDING` joint. An engagement report while a termination is outstanding is ignored; the attempt decides (PR-04)

- Contract clauses interpreted: 6.3, 9.1, 12.2
- Conformance IDs: CT-ARB-07, CT-ARB-13
- Coverage: Exercised. CT-ARB-07 checks engagement and `HOLDING`; CT-ARB-13 checks a repeated HOLD and that an engagement report while a termination is outstanding is ignored.

### I-23 (KOS-MOTION-003)

Point: Releasing the hold at the start of a movement (9.5)

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 201:

> `execution_started` for a movement on a `HOLDING` joint emits a `release_hold` request and sets `ACTIVE`; `hold_released` ends the wait; `hold_release_failed` ends the command `FAILED(BACKEND_REJECTED_DISPATCH)`, sets the joint control state `UNKNOWN` (not `HOLDING`, not `IDLE`) and changes no health state (PR-04)

- Contract clauses interpreted: 9.5
- Conformance IDs: CT-ARB-15, CT-ARB-07
- Coverage: Exercised. CT-ARB-15 checks the release at the start and a failed release ending `FAILED(BACKEND_REJECTED_DISPATCH)` with control state `UNKNOWN` and no health change.

### I-24 (KOS-MOTION-003)

Point: Backend refusal of a STOP

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 202:

> the input `termination_refused` is valid only for a STOP-owned attempt before the backend accepted it: the STOP and every STOP that joined it end `FAILED(BACKEND_REJECTED_DISPATCH)`, the control state is unchanged, no fault is created, and the attempt record shows outcome `REFUSED`. A refusal of another command's termination is not modelled; the bound decides (ERROR_CODES section 2, contract 2.4 a) (PR-04)

- Contract clauses interpreted: 2.4, 6.2; ERROR_CODES section 2
- Conformance IDs: CT-ARB-16
- Coverage: Replaced. Up to contract revision 8 CT-ARB-16 checked the refusal of a STOP-owned attempt and that a refusal of another command's attempt was ignored. Since KOS-MOTION-007 PR-01 a `STOP` that started the termination of an active movement also ends `FAILED(BACKEND_REJECTED_DISPATCH)` when the backend refuses it, and the movement stays in its termination phase under the bound, as contract 6.2 (revision 9) states; CT-ARB-16 checks that clause. The second sentence of this entry no longer describes the code. See section 4, conflict 2.
- Normative effect: none, replaced (section 4)

### I-25 (KOS-MOTION-003)

Point: Backend health

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 203:

> `backend_health` updates what admission sees. `UNAVAILABLE` or `FAULTED` sets control state `UNKNOWN` on a joint that was `ACTIVE`, `HOLDING` or terminating (2.4 c); a backend that becomes available never leaves `UNKNOWN` by itself (13.9). Failing the commands in flight and raising backend and joint faults is PR-05 (PR-04)

- Contract clauses interpreted: 2.4, 13.9
- Conformance IDs: CT-ARB-16, CT-FLT-16, CT-FLT-17
- Coverage: Exercised. These IDs check that losing the backend sets `UNKNOWN` on an active, holding or terminating joint and that the backend becoming available never leaves `UNKNOWN` by itself.

### I-26 (KOS-MOTION-003)

Point: Fault record

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 204:

> every joint fault, whether reported by the backend or decided by the engine, is one record `{fault_id (fault-N, engine-assigned), code, fault_class JOINT or BACKEND, joint_id, command_id, raised_at, state ACTIVE or CLEARED}` on its joint, with a `JOINT_FAULT_RAISED` event; the joint is `FAULTED` while any record is `ACTIVE` (13.3, 13.6). Records are kept after clearing (PR-05)

- Contract clauses interpreted: 1.4, 13.3, 13.5, 13.6
- Conformance IDs: CT-TMO-03, CT-FLT-01, CT-FLT-02, CT-FLT-03, CT-FLT-22
- Coverage: Exercised. These IDs check one record per joint fault with its code and class, `fault_ids` in the joint state, and that a cleared record is kept (CT-FLT-22).

### I-27 (KOS-MOTION-003)

Point: When the cause of a fault is resolved (13.6)

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 205:

> `FEEDBACK_LOST`: valid feedback is being received again. A backend code (`BACKEND_UNAVAILABLE`, `BACKEND_COMMUNICATION_LOSS`, `BACKEND_EXECUTION_FAILURE`): the backend condition was ended by `backend_fault_cleared`. Every other code (`TRACKING_ERROR`, `JOINT_LIMIT_VIOLATION`, `TERMINATION_UNCONFIRMED`): a termination on that joint was confirmed after the fault. A status report alone never resolves a stop-related cause; this is conservative and can be relaxed by a contract clarification (PR-05)

- Contract clauses interpreted: 13.6
- Conformance IDs: CT-FLT-10, CT-FLT-17, CT-FLT-21
- Coverage: Partial. These IDs check that `CLEAR_FAULT` is refused after an unconfirmed termination until a stop is confirmed, and that a status report never clears the fault. That the report leaves the cause unresolved is seen only in the test of CT-FLT-21. The rules for `TRACKING_ERROR`, `JOINT_LIMIT_VIOLATION` and the three backend codes are checked only by tests that are not conformance IDs. The test for `FEEDBACK_LOST` does not isolate its rule, because 13.6 refuses `CLEAR_FAULT` without fresh feedback anyway.
- Normative part: after an unconfirmed termination, `CLEAR_FAULT` for the `TERMINATION_UNCONFIRMED` fault is refused until a stop on that joint is confirmed (CT-FLT-10, CT-FLT-17); a status report does not clear that fault (CT-FLT-21).
- Plan text of CT-FLT-10: After an unconfirmed termination `control_state` is `UNKNOWN`; `CLEAR_FAULT` is refused until a confirmed stop
- Plan text of CT-FLT-17: Recovery path: confirmed `STOP` gives `IDLE`, then `CLEAR_FAULT`; without stop confirmation the joint stays `FAULTED` and `UNKNOWN` and `CLEAR_FAULT` is not an override
- Plan text of CT-FLT-21: A status report on a `FAULTED` and `UNKNOWN` joint can establish control state but never clears the fault; only `CLEAR_FAULT` does
- Deferred part: that a status report leaves the cause of a stop-related fault unresolved, and when the cause of `FEEDBACK_LOST`, of the three backend codes, of `TRACKING_ERROR` and of `JOINT_LIMIT_VIOLATION` is resolved. Clause 13.6 still governs what it states.
- Other tests (not conformance IDs): `tests/lifecycle/test_lifecycle_faults_behaviour.py::test_feedback_lost_is_resolved_by_valid_fresh_feedback_only`; `tests/lifecycle/test_lifecycle_faults_behaviour.py::test_backend_fault_is_resolved_when_the_backend_condition_ends`; `tests/lifecycle/test_lifecycle_faults_behaviour.py::test_stop_related_faults_need_a_confirmed_termination_after_them`

### I-28 (KOS-MOTION-003)

Point: Fault inputs

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 206:

> `joint_fault` accepts only `TRACKING_ERROR` and `JOINT_LIMIT_VIOLATION`; `FEEDBACK_LOST` and `TERMINATION_UNCONFIRMED` are decided by the engine. `backend_fault` takes the three backend codes and an optional joint list (default every joint) and raises one record per affected joint. A report of a code still `ACTIVE` on a joint is ignored and recorded (`duplicate_fault`). `backend_health` stays a separate input, so a backend fault does not change what admission sees (PR-05)

- Contract clauses interpreted: 13.1, 13.4
- Conformance IDs: CT-FLT-01, CT-FLT-02
- Coverage: Partial. CT-FLT-02 checks one record per affected joint, the default of every joint and a listed joint set. CT-FLT-01 reports both joint codes. The refusal of any other code and the ignored `duplicate_fault` report are checked only by tests that are not conformance IDs.
- Normative part: a reported `TRACKING_ERROR` or `JOINT_LIMIT_VIOLATION` faults the joint with that code (CT-FLT-01); a reported backend fault raises one record with its code on each affected joint, which is every joint by default or each listed joint (CT-FLT-02).
- Plan text of CT-FLT-01: A joint fault fails every non-terminal command on the joint with the fault code and faults the joint
- Plan text of CT-FLT-02: A backend fault propagates to every affected joint and command record
- Informative part: the input names `joint_fault`, `backend_fault` and `backend_health` are implementation names (I-1).
- Deferred part: the refusal of any other code by these inputs, the ignored and recorded report of a code still `ACTIVE`, and that a backend fault does not change the backend health that admission sees.
- Other tests (not conformance IDs): `tests/lifecycle/test_lifecycle_faults_behaviour.py::test_joint_fault_inputs`; `tests/lifecycle/test_lifecycle_faults_behaviour.py::test_backend_fault_inputs`

### I-29 (KOS-MOTION-003)

Point: Stop on a fault (13.4)

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 207:

> a fault appends cause `FAULT` to the termination record of every non-terminal movement command and pending `HOLD` on the joint, starting an attempt where none is outstanding; a command never dispatched ends `FAILED` with the fault code at once; an attempt a `STOP` owns is joined. When nothing carries the request (no command on the joint, joint not `IDLE`, backend able to stop) the engine emits one advisory `request_termination` with `command_id` null and the `fault_id`; no confirmation is bound to it (PR-05)

- Contract clauses interpreted: 13.4
- Conformance IDs: CT-FLT-01, CT-FLT-02, CT-FB-04, CT-FLT-15, CT-TMO-08
- Coverage: Exercised. These IDs check the appended `FAULT` cause, a never-dispatched command failing at once, a pending HOLD being stopped, a STOP-owned attempt being joined and the advisory request with `command_id` null (CT-FLT-02).

### I-30 (KOS-MOTION-003)

Point: Feedback loss and degradation (11.5, 13.8)

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 208:

> evaluated at every input and `tick` for a joint with a `RUNNING` command not terminating: feedback `INVALID`, `STALE` (older than `max_feedback_age_ms`) or `MISSING` (that long after the start) raises `FEEDBACK_LOST` and a controlled stop when `feedback_required` is true; otherwise the degradation reason `FEEDBACK_OPTIONAL_UNAVAILABLE` is set and the command continues. Valid feedback ends that reason. A termination at the same reading wins over the loss. `BACKEND_DEGRADED` follows the supplied backend health (PR-05)

- Contract clauses interpreted: 11.5, 13.8
- Conformance IDs: CT-FB-04, CT-FB-05, CT-FLT-09
- Coverage: Exercised. CT-FB-04 checks required feedback loss; CT-FB-05 the optional-feedback degradation reason; CT-FLT-09 `BACKEND_DEGRADED` from the supplied backend health.

### I-31 (KOS-MOTION-003)

Point: Health from faults and degradation

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 209:

> health is recomputed from the records: `FAULTED` while any fault is `ACTIVE`, else `DEGRADED` while a degradation reason remains, else `READY`. Control and health are separate dimensions, each checked against the 13.3 transition tables; a change the tables do not allow raises instead of being applied (PR-05)

- Contract clauses interpreted: 13.3, 13.8
- Conformance IDs: CT-FLT-07, CT-FLT-09, CT-FLT-11
- Coverage: Exercised. CT-FLT-07 drives every listed control and health change and checks that an unlisted one raises; CT-FLT-11 checks `DEGRADED` rather than `READY` while a degradation reason remains.

### I-32 (KOS-MOTION-003)

Point: What never clears a fault (13.9 item 5)

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 210:

> a `status_report`, `backend_fault_cleared`, valid feedback and the end of a degradation reason never clear a fault record and never change `FAULTED`; only an applied `CLEAR_FAULT` does. A report can establish the control state of an `UNKNOWN` joint only (PR-05)

- Contract clauses interpreted: 13.6, 13.9
- Conformance IDs: CT-FLT-02, CT-FLT-17, CT-FLT-21
- Coverage: Exercised. These IDs check that `backend_fault_cleared`, a status report and the backend returning clear no fault record.

### I-33 (KOS-MOTION-003)

Point: `CLEAR_FAULT` (13.6)

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 211:

> admitted by the KOS-MOTION-002 `admit()` with the engine's fault, health and termination view as inputs. It names one fault and clears exactly that one atomically, passing `RUNNING` at that instant (I-3) and ending `COMPLETED(FAULT_CLEARED)`; health returns to `READY` or `DEGRADED` only when no other fault is `ACTIVE`. Every precondition is evaluated again at application; if one no longer holds, nothing is cleared and the input is ignored and recorded. A fault raised after acceptance fails every accepted `CLEAR_FAULT` of the joint (`NEW_FAULT`, with the code of that fault) (PR-05)

- Contract clauses interpreted: 13.4, 13.6
- Conformance IDs: CT-FLT-10, CT-FLT-11, CT-FLT-22
- Coverage: Replaced. These IDs check admission of `CLEAR_FAULT`, that exactly one fault is cleared, and the race with a new fault after acceptance. Since KOS-MOTION-007 PR-02 a termination that begins after acceptance ends the `CLEAR_FAULT` `FAILED(CLEAR_FAULT_INTERRUPTED)` instead of leaving it to be evaluated again at application, as contract 13.4 and 13.6 (revision 10) state; CT-FLT-22 checks that clause. See section 4, conflict 1.
- Normative effect: none, replaced (section 4)

### I-34 (KOS-MOTION-003)

Point: Applying a deferred `CLEAR_FAULT`

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 212:

> with `defer_dispatch`, acceptance and application are separate points. A deferred `CLEAR_FAULT` whose preconditions have lapsed stays pending until `dispatch(command_id, ...)` is called again; the caller drives the application point, the engine has no clock of its own (PR-05)

- Contract clauses interpreted: 13.6
- Conformance IDs: CT-FLT-22
- Coverage: Exercised. CT-FLT-22 accepts a `CLEAR_FAULT` with `defer_dispatch` and applies it on a later `dispatch`. Up to contract revision 9 it also showed that a termination in the window left it pending; from revision 10 (KOS-MOTION-007 PR-02) a termination ends it `FAILED(CLEAR_FAULT_INTERRUPTED)`, and a lapse of another precondition still leaves it pending (the other test below). So the entry no longer describes the code when a termination begins in the window. See section 4, conflict 1.
- Normative effect: none, replaced (section 4)
- Other tests (not conformance IDs): `tests/lifecycle/test_lifecycle_faults_behaviour.py::test_a_deferred_clear_fault_whose_preconditions_lapse_stays_pending`

### I-35 (KOS-MOTION-003)

Point: Open: required feedback lost on a confirmed `HOLDING` joint with no running command

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 213:

> contract 9.5 says it follows section 13, but 13.4 names no trigger for it. It is not modelled in PR-05: no fault is raised for it. Proposed for a contract clarification or for PR-06 if the owner decides

- Contract clauses interpreted: 9.5, 13.4
- Conformance IDs: CT-FB-07
- Coverage: Replaced. An open point when it was written: the behaviour was not modelled. The Owner decided the contract question on 2026-12-31 (section 4, conflict 4), and contract 9.5, 11.5 and 13.4 (revision 8) answer it. Since KOS-MOTION-007 PR-04 the code raises `FEEDBACK_LOST` on such a joint and CT-FB-07 checks the clauses, so this entry no longer describes the code.
- Normative effect: none, replaced (section 4)

### I-36 (KOS-MOTION-003)

Point: Reading of CT-LC-01, CT-TMO-07 and CT-DET-01

Interpretation, quoted from `tasks/KOS-MOTION-003/LIFECYCLE.md` line 214:

> CT-LC-01: one stream reaches each of T2 to T7 (T1 starts every stream); each command record is a continuous chain from admission, no pair is recorded twice, every terminal transition carries a reason code of its state and the others none, and each transition is published once as `COMMAND_STATE_CHANGED`. CT-TMO-07: "every fault-injection scenario" is the set listed in section 12 (I-9); each scenario injects at least one fault; after every limit has passed, each accepted command has exactly one terminal transition, which is the last, and a late input changes nothing. CT-DET-01: each scenario run three times on fresh engines gives equal results, events, command records, joint state, fault records and joint transitions; the clock is the supplied readings (PR-06)

- Contract clauses interpreted: 7.2, 7.5, 14.3
- Conformance IDs: CT-LC-01, CT-TMO-07, CT-DET-01
- Coverage: Exercised. It defines how the three IDs are read, and their tests follow that reading (`tests/lifecycle/test_lifecycle_final.py`).

### I-36 (KOS-MOTION-005)

Label: interpretation, new

Interpretation, quoted from `tasks/KOS-MOTION-005/STORES.md` line 127:

> Joint-level monitoring that is not a command parameter (the age after which feedback counts as stale, `feedback_required`, the loss check of 11.5 and a status report's age limit) reads the active version, because it describes the joint and not one command. A later version may change these for a command already running; the compatibility rule of Q-9 does not cover them. If the owner wants them bound to the command too, that is a contract clarification, not a code change here.

- Contract clauses interpreted: 3.3, 3.4, 11.5
- Conformance IDs: CT-CFG-04
- Coverage: Replaced. The manifest note of CT-CFG-04 cites this interpretation, but the test never exercised the joint-level read of the active version. Since KOS-MOTION-007 PR-03 the code follows contract 3.3 instead, and CT-CFG-04 checks that a running command is monitored under its own version (section 4, conflict 3, decided 2026-12-31).
- Normative effect: none, replaced (section 4)

### I-37 (KOS-MOTION-005)

Label: interpretation, refines Q-3

Interpretation, quoted from `tasks/KOS-MOTION-005/STORES.md` line 109:

> Content identity covers `contract_version`, `command_type`, `target`, `parameters`, `constraints`, `priority`, `deadline_ms` and `execution_timeout_ms`. `client_request_id` is the key; `identity_assertion` and `issued_at` are audit and transport fields and never make two submissions different. Q-3 listed the fields without `constraints` and `priority`; both change what a command does, so identical content needs them equal.

- Contract clauses interpreted: 7.4
- Conformance IDs: CT-ID-01, CT-ID-02
- Coverage: Partial. CT-ID-02 shows that different `parameters`, `constraints` or `deadline_ms` conflict. No test was found that varies `contract_version`, `command_type`, `target`, `priority` or `execution_timeout_ms`, and the audit and transport fields are checked only by a test that is not a conformance ID.
- Normative part: a resubmission with identical content returns the original result (CT-ID-01); content is different when `parameters`, `constraints` or `deadline_ms` differ (CT-ID-02).
- Plan text of CT-ID-01: Identical resubmission returns the original result with `idempotent_replay = true` and creates no second command
- Plan text of CT-ID-02: Same ID, different content: `REQUEST_ID_CONFLICT`
- Deferred part: `contract_version`, `command_type`, `target`, `priority` and `execution_timeout_ms` as content fields, and that `identity_assertion` and `issued_at` never make two submissions different. Clause 7.4 still decides that different content conflicts.
- Other tests (not conformance IDs): `tests/stores/test_idempotency.py::test_audit_and_transport_fields_do_not_make_content_different`

### I-38 (KOS-MOTION-005)

Label: interpretation

Interpretation, quoted from `tasks/KOS-MOTION-005/STORES.md` line 113:

> An idempotent replay (7.4) is not a new submission record: it returns the stored original result, so it is appended to the original record as a replay marker, which keeps one record per distinct decision and keeps lifecycle entries attached to one record. A `REQUEST_ID_CONFLICT` is a different decision and gets its own rejected record. `execution_started_at`, `completed_at` and `result` are derived on read from the appended lifecycle entries, so they cannot be overwritten. Retention drops whole records only, and never an accepted command that is not terminal.

- Contract clauses interpreted: 7.3, 7.4, 15.1, 15.2
- Conformance IDs: CT-LC-05, CT-ID-04, CT-HIS-01
- Coverage: Exercised. These IDs check that a replayed rejection adds no record and that history is append-only. See section 4, conflict 6: contract 15.1 (revision 8) states the same, so the entry is normative since revision 12.
- Other tests (not conformance IDs): `tests/stores/test_history.py::test_an_identical_replay_adds_no_record_and_one_marker`

### I-39 (KOS-MOTION-005)

Label: interpretation

Interpretation, quoted from `tasks/KOS-MOTION-005/STORES.md` line 117:

> `event_id` is `<kind>:<stream id>:<sequence number>` (unique, and within the schema pattern). A sink failure is an exception from `deliver`; it is recorded (sink index, event id, error type) and never reaches the caller, so numbering and execution do not depend on sinks. Command events carry the originating `client_id` (14.5), taken from the submission; joint and backend events carry none, because no single client originates them. `occurred_at` is the caller's UTC audit value, passed through. Tail loss on a stream is invisible to sequence continuity and is found by comparing the consumer's last number with `last_sequence_number` from the status query.

- Contract clauses interpreted: 1.4, 14.3, 14.4, 14.5
- Conformance IDs: CT-EV-03, CT-EV-05
- Coverage: Partial. These IDs check that execution does not depend on sinks and that tail loss is found through the status query. The tests of CT-EV-01 and CT-EV-03 also check unique, schema-valid event ids, numbering that does not depend on sinks, and the sink index and error type of a failure, but the plan does not define those IDs for it. The originating client on command events is checked only by a test that is not a conformance ID; the exact form of `event_id` and the unchanged `occurred_at` only by the golden traces. No test was found that checks the event id in the record of a sink failure.
- Normative part: a sink failure never reaches the caller and does not change execution (CT-EV-03); tail loss is found through the status query, by comparing the consumer's last number with `last_sequence_number` (CT-EV-05).
- Plan text of CT-EV-03: Execution continues when no subscriber is attached or notification delivery fails
- Plan text of CT-EV-05: Clients tolerate transports that are best effort: gaps are detected only where sequence continuity is provided, and state queries recover
- Deferred part: the form and uniqueness of `event_id`, what the record of a sink failure holds, numbering that does not depend on sinks, the originating `client_id` on command events and its absence on joint and backend events, and `occurred_at` passed through unchanged. Clauses 14.3 to 14.5 still govern what they state.
- Other tests (not conformance IDs): `tests/stores/test_events.py::test_command_events_carry_the_originating_client`

### I-40 (KOS-MOTION-004)

Interpretation, quoted from `tasks/KOS-MOTION-004/BACKEND.md` line 119:

> The capability declaration shape of section 3, an additive extension of the `backend` description. Contract finding C-1: 17.2 defines no format

- Contract clauses interpreted: 17.2
- Conformance IDs: CT-BE-01
- Coverage: Exercised. CT-BE-01 validates the S1 declaration and fails when any one of the twelve items is omitted. Contract finding C-1 (17.2 defines no format) stays open.

### I-41 (KOS-MOTION-004)

Interpretation, quoted from `tasks/KOS-MOTION-004/BACKEND.md` line 120:

> A dispatch refused by the capability check ends the command `FAILED(BACKEND_REJECTED_DISPATCH)` with the capability named in the record detail; `BACKEND_CAPABILITY_UNSUPPORTED` stays an admission code

- Contract clauses interpreted: 17.3; ERROR_CODES section 2
- Conformance IDs: CT-BE-02
- Coverage: Exercised. CT-BE-02 checks that an undeclared operation is never sent and the command ends `FAILED(BACKEND_REJECTED_DISPATCH)` naming the capability. See section 4, conflict 5: ERROR_CODES section 2 (revision 8) states the same, so the entry is normative since revision 12.

### I-42 (KOS-MOTION-004)

Interpretation, quoted from `tasks/KOS-MOTION-004/BACKEND.md` line 121:

> The simulator is S1 only and scripted; "simulated" appears in every output

- Contract clauses interpreted: 17.7
- Conformance IDs: CT-BE-08
- Coverage: Exercised. Since contract revision 11 (KOS-MOTION-007 PR-05) CT-BE-08 checks that every answer and report the S1 simulator sends through the driver, its declaration and its health carry the simulated marker. "S1 only and scripted" describes the simulator and needs no test of its own.
- Other tests (not conformance IDs): `tests/backend/test_simulator.py::test_every_output_is_marked_simulated`; `tests/runtime/test_driver.py::test_the_simulated_marker_reaches_the_trace`

### I-43 (KOS-MOTION-004)

Interpretation, quoted from `tasks/KOS-MOTION-004/BACKEND.md` line 122:

> Pull model: the backend produces reports, the driver collects them with `poll`; 17.4 allows event or poll

- Contract clauses interpreted: 17.4
- Conformance IDs: CT-BE-04
- Coverage: Exercised. CT-BE-04 drives the lifecycle only from reports collected by `poll`.

### I-44 (KOS-MOTION-004)

Interpretation, quoted from `tasks/KOS-MOTION-004/BACKEND.md` line 123:

> A termination request names its target (`request_termination(..., target=)`), because a STOP with nothing running opens an attempt of its own whose reference no dispatch created; a simulator then stops the named joint. Additive: a backend that has the reference ignores the target. `release_hold` echoes the reference of the movement that asks for the release (the engine's request), so a backend does not look it up

- Contract clauses interpreted: 17.4, 17.5
- Conformance IDs: CT-BE-07
- Coverage: Exercised. CT-BE-07 checks that a confirmation for another target is ignored and that a STOP with nothing running is confirmed only by a bound confirmation. The `target` argument goes beyond the 17.4 operation list (section 6).

### I-45 (KOS-MOTION-004)

Interpretation, quoted from `tasks/KOS-MOTION-004/BACKEND.md` line 124:

> A backend rejection reason is free text and may name a device, a bus or a vendor; it is kept in the driver log (a diagnostic, not public output) and the record detail says only `BACKEND_REFUSED`, so CT-BE-03 can hold (found while writing the identifier scan). The integration directory runs inside the manifest gate (`make test-unit`) as well as under `make test-integration`, because the manifest gate needs every IN_SCOPE test to be discovered and run in one place

- Contract clauses interpreted: 4.1, 17
- Conformance IDs: CT-BE-03
- Coverage: Exercised. CT-BE-03 scans every public output and checks that a backend's free-text refusal stays in the driver log.

### I-46 (KOS-MOTION-004)

Interpretation, quoted from `tasks/KOS-MOTION-004/BACKEND.md` line 125:

> The engine can ask for a stop that no command carries (a fault on a joint that is not idle with no attempt outstanding, interpretation I-29 of KOS-MOTION-003: the request has no command and no reference). The driver gives it a reference of its own (`advisory-<fault id>`), sends it when controlled stop is declared, and has no engine input for the answer, so the answer and any confirmation are logged only and the joint stays as the engine records it. Found by the PR-06 property test: the PR-04 driver took the request for a command's and reported a loss of the backend. `Driver.joint_fault` is the wrapper that executes such requests

- Contract clauses interpreted: 13.4, 17.4
- Conformance IDs: CT-BE-09
- Coverage: Partial. Since contract revision 11 (KOS-MOTION-007 PR-05) CT-BE-09 checks that the stop is sent with a reference of the driver's own when controlled stop is declared and not otherwise, that it is no loss of the backend, and that its answer and confirmation change no command or joint state.
- Normative part: a stop that the engine asks for with no command is sent with a reference of the driver's own when controlled stop is declared, is not reported as a loss of the backend, and its answer changes no command or joint state (CT-BE-09).
- Plan text of CT-BE-09: A stop that the engine asks for with no command is sent with a reference of the driver's own when controlled stop is declared, is not reported as a loss of the backend, and its answer changes no command or joint state
- Informative part: the form of the reference (`advisory-<fault id>`), the name of the wrapper `Driver.joint_fault`, and that the answer is kept in the driver log, a diagnostic.
- Other tests (not conformance IDs): `tests/runtime/test_driver.py::test_the_stop_is_sent_with_a_reference_of_the_drivers_own_and_is_no_backend_loss`; `tests/runtime/test_driver.py::test_without_the_declared_capability_nothing_is_sent`

## 3. Interpretations outside the named range

None since revision 8: the Owner decided on 2026-12-31 that I-45 and I-46 join section 2.

## 4. Apparent conflicts with contract clauses (for the Owner)

In each case the contract clause governs. The Owner decided all six on 2026-12-31; the last column records each decision. Since task KOS-MOTION-007 (PR-01 to PR-04) the implementation follows the clauses in all six. So, since contract revision 12, the entries of conflicts 1 to 4 are replaced and not normative (coverage Replaced in section 2), and I-41 and I-38 (conflicts 5 and 6) are normative, because the clauses clarified in revision 8 state the same and their code did not change.

| # | Interpretation | Clause | Apparent conflict | Decision of 2026-12-31 |
|---|---|---|---|---|
| 1 | I-33, I-34 (KOS-MOTION-003) | 13.4 (row "`CLEAR_FAULT` accepted but not yet applied") and 13.6 | The contract says that if a new fault or a termination begins between acceptance and application, the `CLEAR_FAULT` ends `FAILED` with the new fault's code and neither fault is cleared. The implementation keeps a deferred `CLEAR_FAULT` pending while a termination is outstanding and, when that termination is confirmed and no new fault follows, applies it later and ends `COMPLETED(FAULT_CLEARED)` (CT-FLT-22, the case "the same window with a termination that is confirmed"). The contract does not say which code applies when a termination begins and no new fault follows, so the clause may be ambiguous rather than contradicted. | The code follows the clauses: a `CLEAR_FAULT` accepted before a termination begins ends `FAILED` and clears nothing (task KOS-MOTION-007, PR-02). With no new fault the reason is `CLEAR_FAULT_INTERRUPTED` (contract 13.4 and 13.6, revision 10). |
| 2 | I-24 (KOS-MOTION-003) | 6.2 and ERROR_CODES section 2 (`BACKEND_REJECTED_DISPATCH`), with 2.4 (a) | The contract says a STOP whose request the backend refuses before accepting a termination attempt ends `FAILED(BACKEND_REJECTED_DISPATCH)`, and the control state changes only as 2.4 (c) requires. I-24 models a refusal only for an attempt the STOP owns. When a STOP starts the termination of an active movement (that command owns the record, I-20) and the backend refuses, the refusal is ignored (`not_a_stop_attempt`, CT-ARB-16) and the bound decides: `FAILED(TERMINATION_UNCONFIRMED)`, joint `FAULTED` and `UNKNOWN`. The outcome is more conservative than the clause, but it is not the outcome the clause names. | The code follows the clauses: the `STOP` ends `FAILED(BACKEND_REJECTED_DISPATCH)` when the backend refuses it (task KOS-MOTION-007, PR-01, first because it matters for safety). The movement stays in its termination phase under the bound (contract 6.2, revision 9). |
| 3 | I-36 (KOS-MOTION-005) | 3.3 ("A command MUST NOT be reinterpreted under a newer configuration") and 3.4 | Joint-level monitoring of a command already running (`max_feedback_age_ms`, `feedback_required`, the loss check of 11.5 and a status report's age limit) reads the active configuration version, so a later activation can change how a running command is monitored. The interpretation itself says that binding these to the command would be a contract clarification. | The code follows the clauses: a running command is monitored under the configuration bound to it (task KOS-MOTION-007, PR-03). No clause changes. |
| 4 | I-35 (KOS-MOTION-003) | 9.5 ("A hold that fails or loses valid feedback follows section 13") | Loss of required feedback on a confirmed `HOLDING` joint with no running command is not modelled: no fault is raised. The interpretation records this as an open point because 13.4 names no trigger for it. | Contract clarified in revision 8 (9.5, 11.5, 13.4 and `FEEDBACK_LOST`): a `HOLDING` joint that loses required feedback is faulted. The code follows (task KOS-MOTION-007, PR-04, CT-FB-07). |
| 5 | I-41 (KOS-MOTION-004) | ERROR_CODES section 2 (`BACKEND_REJECTED_DISPATCH`: "Backend refused to start execution, or refused a `STOP` before accepting a termination attempt") | A dispatch that Motion's own capability check refuses ends `FAILED(BACKEND_REJECTED_DISPATCH)`, although the backend refused nothing and the request was never sent. Lower confidence: the code may be meant to cover any refusal at dispatch, but its definition names only the backend. | Contract clarified in revision 8: `BACKEND_REJECTED_DISPATCH` covers Motion's own capability refusal. No behaviour change. |
| 6 | I-38 (KOS-MOTION-005) | 15.1 ("a queryable record per submission") | An identical replay is appended to the original record as a replay marker and gets no record of its own. Lower confidence: the replay is still recorded and queryable, but not as a record per submission. | Contract clarified in revision 8 (15.1): an identical replay is recorded on the original record. No behaviour change. |

## 5. Gap list: interpretations no conformance ID exercises

The row below has coverage None in section 2 (I-1). It is deferred: it is not normative until a contract revision settles its semantics and conformance coverage. I-4, I-18, I-42 and I-46 left this list in contract revision 11, when the tests of CT-TMO-12, CT-CMP-04, CT-BE-08 and CT-BE-09 were written (KOS-MOTION-007 PR-05). I-35, and I-36 of KOS-MOTION-005, left it in contract revision 12: they are replaced (section 4), and CT-FB-07 and CT-CFG-04 check the clauses that replaced them.

| ID | Task | Coverage | Conformance ID | Test |
|---|---|---|---|---|
| I-1 | KOS-MOTION-003 | None | none proposed | Not a behaviour: it says that the engine's functions and inputs have implementation names and that semantics use only contract names and codes. |

Entries with coverage Partial are normative only in the normative part of their detail entry, which also names the informative and deferred parts: I-2 (KOS-MOTION-003), I-3 (KOS-MOTION-003), I-4 (KOS-MOTION-003), I-7 (KOS-MOTION-003), I-11 (KOS-MOTION-003), I-17 (KOS-MOTION-003), I-21 (KOS-MOTION-003), I-27 (KOS-MOTION-003), I-28 (KOS-MOTION-003), I-46 (KOS-MOTION-004), I-37 (KOS-MOTION-005), I-39 (KOS-MOTION-005).

## 6. Numbering and contract findings already recorded

- I-36 is used twice. `tasks/KOS-MOTION-005/STORES.md` labels its entry "I-36 (interpretation, new)" although `tasks/KOS-MOTION-003/LIFECYCLE.md` already had an I-36; both are accepted in their review records, and the manifest note of CT-CFG-04 cites the KOS-MOTION-005 one. This annex keeps both numbers as recorded and tells them apart by task. Renumbering would change accepted records; the Owner decided on 2026-12-31 to keep both.
- Contract findings recorded earlier and still open, which this annex does not settle: the I-3 gap in 7.8 and the I-7 gap in 13.4 (KOS-MOTION-003 review), C-1 (17.2 defines no capability declaration format; I-40), and Q-2, Q-9 and Q-10 of KOS-MOTION-005.
- Extensions beyond the 17.4 operation list that a contract revision would need to state if these interpretations were folded into the contract: the `target` argument of `request_termination` (I-44) and the driver's own reference for an advisory stop (I-46).

## 7. Counts

- Interpretation entries in the task records: 47 (numbers I-1 to I-46; I-36 twice), all in section 2.
- Coverage (47): 40 are exercised by at least one existing conformance ID (Exercised 28, Partial 12); 1 is a superseded scoping statement that maps to the ID it scoped (I-8, CT-LC-05); 5 are replaced, and the conformance IDs listed for them check the clauses that replaced them (I-24, I-33, I-34 and I-35 of KOS-MOTION-003, I-36 of KOS-MOTION-005); 1 has no conformance ID that exercises it (None 1, I-1).
- Normative effect (47): 41 normative where the numbered clauses are silent, of which 12 (coverage Partial) only in their normative part; 5 replaced (section 4) and 1 deferred (section 5).
- Distinct conformance IDs that exercise an entry: 61.
