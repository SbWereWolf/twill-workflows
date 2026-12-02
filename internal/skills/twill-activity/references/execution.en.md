# Execution — Executor Work

Apply [R05, R14, R17–R19, R22–R29](../../../../language/INVARIANTS.en.md).

## Entry

Require current Role/Operation assignment, Execution Admission, accepted Preparation, the frozen execution Contract, accepted ExecutionPlan, applicable inputs and current findings history. A Handoff from Preparation does not replace actual DoR confirmation. Resume the indicated WorkStep; do not re-derive the accepted solution because the Session is fresh.

## Work sequence

1. Verify input identity and applicable Evidence. Distinguish unchanged accepted results from outputs invalidated by changed inputs. Document a material mismatch against its original criterion; do not quietly revise the Contract.
2. Carry out the assigned subject actions. Produce files, analysis, code or external state as required. Use the selected ActivityTemplate and specialist instructions only within the existing authority. A process checklist without the subject Result is insufficient.
3. For a partial resume, use already confirmed WorkSteps when applicable; perform only the remaining necessary work. Separate verified progress from activity volume when reporting Pace.
4. Execute the prescribed VerificationMethods on the actual result. Capture method/command, start and finish where available, relevant environment, exit/outcome, input/result revisions and output artifact references. Record an interrupted check as incomplete, not passed. A nonzero exit can be expected Evidence in a supplied RED template; interpret against the agreed criterion.
5. **Assess and resolve material effects before Submission.** Inspect the actual diff/actions and their materially affected boundaries against original Scope, preserved behavior/state and applicable compatibility obligations. Apply [DC07–DC11](../../../../language/decisions/INDEX.en.md) and the [decision policy](../../../../language/policies/DECISION-POLICY.en.md). For an authorized necessary or expressly permitted effect record grounds and applicable Evidence. For a confirmed prohibited within-Scope effect, correct it **during current authorized Work** before conforming Submission; for an actual out-of-Scope change remove the extra change or invoke the existing authorized deviation route. For material uncertainty perform the contracted targeted check if available; otherwise record unfulfilled criterion and stop dependent work. Never present a known prohibited effect as compliant merely by disclosing it. This self-check is not Reviewer Inspection. Do not automatically run every system/release test; verify the contracted affected boundaries.
6. If a new idea is useful but outside Scope, propose a separate DeferredProposal. Do not improve it now or make it a new acceptance gate. If an existing accepted obligation becomes impossible, preserve the evidence and report the original unmet criterion rather than restating it.
7. For every material WorkStep Result record its original criterion, actual evidence/absence, a closed outcome from DC05 and any applicable subject class, the Executor-authorized action taken and actual next disposition. Only a conforming, supported ResultRevision is presented as conforming Submission. Otherwise record exact unmet obligation and authorized pending continuation (DC11). Prepare Handoff; the Reviewer receives an identified submitted version, not an informal discussion. Stop at the operation boundary.

**Material conclusion gate:** [Decision policy P01–P04](../../../../language/policies/DECISION-POLICY.en.md). `failed`, `undetermined`, and `known prohibited` are not silent `continue` cases. Recording a conclusion without choosing its prescribed authorized action leaves the WorkStep incomplete.

## Failure distinctions

- A failing check is not a ScopeDeviation by itself. Continue authorized subject work as specified by the current Contract, without inventing hidden reviewer cycles. This guide does not guarantee finite time inside Work.
- Once formally submitted, do not continue editing the inspected result without a permitted operation. A later correction is another identified ResultRevision.
- Use the pre-established work binding: save/read back task-file records and notify the recipient, or use the managed owner. Do not invent unperformed decisions; missing a special Twill API does not prevent task-file recording.
- Do not change an expected result, remove an assertion, suppress a check or edit a frozen obligation to achieve GREEN.

## External state

Before an effectful action, establish the target and its identity, authorized conditions and available observation method. If an earlier response is missing, inspect the target to determine whether the intended effect already happened. Repeat only under the supplied safe-repeat policy. Do not promise universal rollback or infer completion from intent. Record ExternalEffectObserved only from an actual observation; report unsupported observation honestly.

## Output

[Result](../../../../language/records/result.json) contains actual produced artifacts or external identity, verification Evidence and limitations. [Evidence](../../../../language/records/evidence.json) supports named criteria on that revision. [Handoff](../../../../language/records/handoff.json) points to those records and the prescribed next operation. Registration receipts are reported only if observed.
