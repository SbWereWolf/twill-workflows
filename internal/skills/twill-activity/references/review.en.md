# Inspection and original-DoD decision — Reviewer

Apply [R07–R10, R14–R21, R24–R25](../../../../language/INVARIANTS.en.md). Review and acceptance decisions are distinct from the Harness's registration of their events.

## Entry

Require an assigned Reviewer operation, submitted ResultRevision, Contract/criteria and the applicable Evidence. For primary Inspection require the authorized `INITIAL_OPEN` (Preparation) or `JOINT_OPEN` (Execution) window of the same Activity register. For DoD evaluation after corrections, no new window is required or permitted.

Do not treat Executor prose as your judgment. Read the necessary primary material and result. Use a separate assigned context where the host provides it; do not claim independence merely by changing the role label in the same context.

## Primary Inspection

1. **Pin the subject.** Establish the exact submitted result, unchanged Contract revision, applicable inputs and previous accepted results.
2. **Evaluate each original criterion.** Distinguish existence, structural validity, actual observed behavior and semantic suitability. Use `confirmed`, `refuted` or `undetermined` with supporting Evidence, not ungrounded confidence. Evaluate achievement of Goal as well as formal compliance; do not create a new criterion from an alternative interpretation.
3. **Independently inspect relevant effects and preserved obligations.** Assess actual submitted ResultRevision/diff, affected existing behavior/states, original Scope, preserved compatibility and any authorized dependent changes. Independently inspect primary observations and sufficiency of Executor Evidence; its self-report is not your confirmation. Classify with [DC07–DC10](../../../../language/decisions/INDEX.en.md); a known prohibited effect is nonconforming even when declared, and material unknown compliance cannot count as confirmed. Use contracted affected-boundary extent, not a new unrelated full-system audit.
4. **Classify observations and select mandatory decisions.** Within the authorized primary window, a demonstrated violation of an original mandatory obligation becomes a grounded Finding. Confirmed out-of-Scope actions also use the applicable ScopeDeviation procedure, not just a preference. An optional benefit is a DeferredProposal and not an Acceptance blocker. Unknown allegations are `undetermined`: record the missing basis and withhold original criterion confirmation, without inventing a Finding. Apply the relevant [decision class and action](../../../../language/policies/DECISION-POLICY.en.md) and record the actual decision; identification alone is not completion.
5. **Collect within the one window.** Include allowed Executor contributions in the same joint Execution window. Do not give either role a separate reopening. Preserve every prior Finding's meaning; no after-the-fact expansion under the same ID.
6. **Make closures actionable.** For each mandatory Finding identify the violated obligation and Evidence, affected subject, applicability conditions, required corrected state and VerificationMethod. Ask for the smallest sufficient result, not a preferred architecture.
7. **Finish the inspection.** Propose CompleteInspection and FreezeFindings through the host. Empty Findings still require all DoD conditions to be confirmed. If corrections are needed, transfer the frozen list, not an open-ended conversation. Do not modify the inspected code/document yourself.

Use [review.json](../../../../language/records/review.json) and [findings.json](../../../../language/records/findings.json). `review_kind: Inspection` is not interchangeable with `CorrectionReview`.

## DoD evaluation

Use the decisions and applicable Evidence already obtained, including the mandatory effect/preservation assessment for applicable boundaries. Each material conclusion has a named closed outcome and a recorded authorized action or explicit pending blocker. Do not repeat primary Inspection merely to perform final accounting. Confirm that all original mandatory criteria are supported and OutstandingFindings is empty.

- With both conditions true, supply the positive decision for AcceptPhase. Optional polishing cannot withhold it.
- With either condition false or undetermined, state the original unmet criteria. After final Freeze, request RecordNonAcceptance rather than adding Findings or inventing a repair route.
- If the selected template explicitly allows a no-change outcome, evaluate its approved basis. Missing output is not an authorized skip. This package adds no universal SKIPPED state.

Actual decisions and fixed revisions are recorded through the selected binding. Task-file save/readback is sufficient recording for an independent task; notify the next participant. Managed tasks require their public owner. Do not invent an unmade Reviewer or Customer decision.

## ScopeDeviation branch

A first confirmed out-of-Scope act yields one specific CorrectionDirective grounded in the existing Contract. A repeated confirmed deviation references that directive, preserves evidence, and routes the decision to Customer. Defined reversible offending changes are reverted only through an authorized operation; irreversible effects need the relevant supplied procedure, not an invented promise.

Customer chooses `keep` or `replace`; neither is automatic. Continue only under the recorded authorized decision. This branch cannot renew a denied Remediation repeat, reopen findings, or treat an ordinary failing correction as misconduct. Deliver the issue through recorded Handoff, not an informal side conversation.
