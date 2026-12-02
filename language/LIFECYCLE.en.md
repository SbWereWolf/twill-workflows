# Lifecycle and state vocabulary

This is the interpretation of the existing states and C/E facts, not a replacement runtime. Each Activity has exactly Preparation then Execution. The selected binding determines real recording, not the existence of a special server.

| Current state | Allowed next state | Required condition / actual fact |
|---|---|---|
| WAITING_FOR_DOR | WORK | Actual Admission (C03/E03), applicable DoR confirmed; Execution additionally has accepted Preparation and frozen Contract |
| WORK | SUBMITTED | C04/E04 identifies ResultRevision and Evidence |
| SUBMITTED | INSPECTION | Assigned Reviewer; authorized initial or joint FindingsWindow |
| INSPECTION | FINDINGS_FROZEN | C06/E06 complete; C07/E07 preserves registered meaning |
| FINDINGS_FROZEN | DOD_VALIDATION | No outstanding mandatory Findings |
| FINDINGS_FROZEN | REMEDIATION | Nonempty frozen original residual and first-pass authority |
| REMEDIATION | CORRECTION_REVIEW | C08/E08 submitted correction revision and Evidence |
| CORRECTION_REVIEW | DOD_VALIDATION | Reviewed empty residual, previously closed obligations remain supported |
| CORRECTION_REVIEW | REMEDIATION | Reviewed nonempty strict subset, earlier closures supported, actual C10/E11 |
| CORRECTION_REVIEW | NOT_ACCEPTED | Equal/incomparable residual, reintroduced closure or altered original obligation; no repeat |
| DOD_VALIDATION | ACCEPTED | Original DoD confirmed on current Result and empty residual; actual Reviewer decision |
| DOD_VALIDATION | NOT_ACCEPTED | Original mandatory criterion refuted or undetermined, or mandatory Finding remains |
| ACCEPTED | HANDOFF_COMMITTED | Result/decisions saved and read back; addressed notification actually sent |

`WAITING_FOR_DOR` may remain while authorized observations/clarifications resolve missing inputs. This is not permission for dependent implementation. `NOT_ACCEPTED` has no autonomous edge to a fresh Inspection, new findings package or renamed equivalent Task. The language does not invent an unspecified recovery policy.

## Two concurrent semantic tracks, not a misleading linear chat

Handoff is also used between Executor Submission and Reviewer Inspection and between correction Operations. Such a transfer does not force Phase state to `ACCEPTED` or add another Phase. `HANDOFF_COMMITTED` is the existing phase-completion label, while `HandoffRegistered` records an actual transfer for its stated disposition. A submitted-result Handoff and an accepted-result Handoff must say which they are.

The FindingsRegister follows `INITIAL_OPEN → INITIAL_FROZEN → JOINT_OPEN → FINAL_FROZEN`. Initial formation belongs to Preparation Inspection; the one shared reopening belongs to Execution Inspection. This reopening may add new Findings but never rewrite existing obligations. A session change creates no window. Each frozen revision has its own initial residual for the first pass, without erasing earlier closures.

## Strict residual rule

For a current frozen register, let U_prev be the actual pre-pass set and U_next the set after attributed CorrectionReview, including any previously closed Finding whose original subject is now affected and no longer confirmed.

- U_next empty and closures supported: evaluate original DoD; no repeat.
- U_next nonempty strict subset of U_prev with prior closures supported: eligible for C10; wait for actual authorization.
- U_next equal to or not a subset of U_prev: no next pass.
- Unproven closure stays outstanding. A smaller count or an Executor claim is not proof.

A first pass requires no prior decrease. The same rule governs Preparation and Execution correction. A new accepted artifact does not invalidate evidence for an unchanged independent preparation artifact; establish actual applicability.

## Subject dispositions and task completion

A Goal-bound unchanged/no-opportunity outcome is an evaluated Result, not universal `SKIPPED` state. DoD accounting is not a second primary Inspection. Acceptance of the last Activity does not itself complete Task delivery: all Goal and delivery predicates remain applicable.

Read [authority](AUTHORITY.en.md), [events](EVENTS.en.md) and [decision tables](decisions/INDEX.en.md) for who may make and record each decision. Finite permitted residual decreases do not guarantee finite time inside Work.
