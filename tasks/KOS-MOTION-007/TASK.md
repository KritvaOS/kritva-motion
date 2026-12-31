# KOS-MOTION-007: Make the implementation follow contract revision 8

Status: IN_PROGRESS. Proposed and merged on 2026-12-31 (kritva-motion pull request 104); the Owner gave the go-ahead to build the same day, with open items 8 and 9 answered as section 5 suggests (chat, 2026-12-31 11:31 UTC: "Yes, build Motion"). The go-ahead of 11:31 named the three code changes; the Owner added PR-04 at 11:52 UTC ("Yes to both", the second point being the held joint that stops sending readings). PR-06 (the next contract version's interface) is not included. After PR-04 the Owner agreed to a contract pull request that records the outcome in Annex A (chat, 2026-12-31 13:48 UTC: "Yes, both steps"): contract DRAFT revision 12 marks the entries of section 4, conflicts 1 to 4, as replaced and makes I-41 and I-38 normative. No weight, no credit.
Task owner: Dinesh (repository owner). Architecture and safety reviewer roles: Dinesh, interim (D-047); the review is not independent and every record says so.
Depends on: contract DRAFT revision 8 (kritva-motion pull request 103) merged. The Owner decided on 2026-12-31 that, for three apparent conflicts of Annex A section 4, the code follows the contract.
Relation to KOS-MOTION-006 (kritva-program D-233, approved, not baselined or started): that plan keeps the engine, stores and driver unchanged and names a linked follow-up, "probably KOS-MOTION-007", for runtime fixes. This is that follow-up.

## 1. Scope

In order. PR-01 comes first because it matters for safety.

| PR | Change | Annex A section 4 | Contract | Open question first |
|---|---|---|---|---|
| PR-01 | A `STOP` whose termination the backend refuses before accepting an attempt is reported as refused when the refusal arrives, also when the `STOP` started the termination of an active movement | conflict 2 (I-24 of KOS-MOTION-003) | 2.4 (a), 6.2, ERROR_CODES section 2 | Contract open item 9 |
| PR-02 | A `CLEAR_FAULT` accepted before a termination begins is never applied later: it ends `FAILED` and clears nothing | conflict 1 (I-33 and I-34 of KOS-MOTION-003) | 13.4, 13.6 | Contract open item 8 |
| PR-03 | A running command is monitored under the configuration bound to it at admission, not the active one | conflict 3 (I-36 of KOS-MOTION-005) | 3.3, 3.4, 11.5 | None |
| PR-04 | A `HOLDING` joint that loses required feedback raises `FEEDBACK_LOST` | conflict 4 (I-35 of KOS-MOTION-003) | 9.5, 11.5, 13.4 | None |
| PR-05 | Tests for CT-TMO-12, CT-CMP-04, CT-BE-08 and CT-BE-09, which become IN_SCOPE | gap list, section 5 | plan revision 5 | None |
| PR-06 | Adopt contract section 21 in the schemas and the implementation. Starts only on a separate go-ahead, because it breaks existing clients and submission results (contract 21.6) | none | 21 | Contract open item 10 |
| PR-07 | Verification and acceptance record, no tag | none | none | None |

## 2. Out of scope

Anything else in the engine, stores or driver; the KOS-MOTION-006 clarification work; the Core security interface (section 16 stays PROVISIONAL, CT-AUTH IDs stay DEFERRED); transport, persistent storage, hardware; any physical or safety validation (gate V2-M6, HOLD); a tag.

## 3. Proposed acceptance criteria

Section 3E of `ACCEPTANCE_CRITERIA.md` holds them from PR-01 on; the Owner approves them by merging PR-01. Open items 8 and 9 are answered in AC-701 and AC-702.

| AC | Criterion | Evidence |
|---|---|---|
| AC-701 | When the backend refuses the termination that a `STOP` requested before accepting an attempt, the `STOP` and every `STOP` that joined it end `FAILED(BACKEND_REJECTED_DISPATCH)` when the refusal arrives, not when the bound expires. The refusal creates no fault by itself and changes the control state only as 2.4 (c) requires. The movement command stays in its termination phase under its bound and ends `FAILED(TERMINATION_UNCONFIRMED)` without confirmation (contract 6.2, revision 9). | CT-ARB-16 extended; a test that fails on the code before the change |
| AC-702 | A `CLEAR_FAULT` accepted while no movement or termination was active, where a termination begins before its application, ends `FAILED` with the new fault's code if a fault follows, otherwise with a reason of its own that a contract revision adds (Owner decision of 2026-12-31). Neither fault is cleared, and it is not applied after the termination is confirmed. | CT-FLT-22 case "termination confirmed" changed; a test that fails before the change |
| AC-703 | For a running command, `max_feedback_age_ms`, `feedback_required`, `feedback_timeout_policy` and a status report's age limit come from the configuration bound at admission. Activating a later configuration during the run changes none of them. A joint with no running command uses the active configuration. | CT-CFG-04 extended or a new ID; a test that fails before the change |
| AC-704 | On a `HOLDING` joint with no running command and `feedback_required` true in the active configuration, loss of required feedback raises `FEEDBACK_LOST`: a stop is requested if supported, the hold is released as in the 13.4 row for a confirmed `HOLD`, health becomes `FAULTED` and a fault event is published. With `feedback_required` false, health becomes `DEGRADED` (`FEEDBACK_OPTIONAL_UNAVAILABLE`). | CT-FB-07 (plan revision 7) with one dedicated test |
| AC-705 | CT-TMO-12, CT-CMP-04, CT-BE-08 and CT-BE-09 each map to exactly one dedicated test and are IN_SCOPE in the manifest. | Manifest gate |
| AC-706 | Every other IN_SCOPE test passes. A test whose expectation a decided change alters is named in its pull request with the clause that changes it. A golden trace changes only with a contract-section reference. | `make test-unit`, `make test-integration`, `make test-regression` |
| AC-707 | PR-06 only, on a separate go-ahead from the Owner: every schema has `$id` `urn:kritva:motion:contract:<name>:<version>` and `contract_version` fixed by `"const"`; every message carries `contract_version`; a rejected submission result carries `errors` with `severity` and a closed code list; admission rejects any version it does not support. The pull request lists what breaks. | Schema tests, admission tests, contract 21.6 |

## 4. Governing rules

1. The contract (revision 8 or later) is the baseline. The task adds no state, phase, reason code or contract field beyond what an approved contract revision states. Open items 8 and 9 are answered in the contract before PR-02 and PR-01 use them.
2. Each pull request adds a failing test first and a negative control that fails on the old behaviour.
3. One change per pull request; the Owner merges each one.
4. DEFERRED IDs are never reported as passed. Evidence is software evidence only, never physical or safety validation.
5. Baseline, weight, milestone and credit change only through kritva-program decisions.

## 5. Questions before the build

| Item | Question | Suggestion |
|---|---|---|
| Contract open item 9 (PR-01) | When the backend refuses the termination that a `STOP` requested, what becomes of the movement command? | The `STOP` reports the refusal at once, and the movement stays in its termination phase under the bound, so an unconfirmed stop still ends `TERMINATION_UNCONFIRMED` with the joint `FAULTED` and `UNKNOWN`, as it does today. |
| Contract open item 8 (PR-02) | Which reason does an interrupted `CLEAR_FAULT` end with when no new fault follows? | A new `FAILED` reason, distinct from the admission code `FAULT_NOT_CLEARABLE`, as the KOS-MOTION-006 plan proposed. Adding it is a small contract revision. |
| Contract open item 10 (PR-06) | Which version string does the next contract carry, and does Motion accept version 0.1.0 for a transition period? | Settled by the section 1.2 classification (D-233, decision 4) before PR-06. |

## 6. Honest limits

The tests will show that the pure engine, stores and driver follow the clarified clauses for supplied, ordered inputs. They do not show real-time behaviour, a real backend's refusal semantics, or physical stopping. The review is the interim D-047 role, not independent.
