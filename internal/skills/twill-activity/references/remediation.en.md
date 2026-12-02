# Remediation and CorrectionReview

Apply [R07–R15, R22, R24–R26](../../../../language/INVARIANTS.en.md). This guide operates on one frozen register revision. The authorized joint window between Phases is not a Remediation repeat and never rewrites previous Finding obligations.

## Executor: first RemediationPass

**Entry:** assigned Remediation, the applicable frozen nonempty OutstandingFindings, fixed Contract/Result references and authorized scope. The first pass does not require evidence of a prior decrease; that requirement would prevent remediation from ever starting.

1. Read each original closure condition and the precise violation Evidence. Preserve the register's identity and immutable fields.
2. Map the smallest sufficient changes to existing Finding IDs. Explain any dependent change by why it is necessary, not by labelling it with an ID. Do not fix unrelated opportunities or undertake optional refactoring.
3. Make the corrections on a new ResultRevision without mutating the submitted snapshot. Run the agreed closure checks and relevant affected checks. Do not impose a blanket complete-system regression after each correction.
4. Classify affected consequences using [DC07/DC08](../../../../language/decisions/INDEX.en.md): a material prohibited side effect cannot be presented as resolved merely because it is disclosed; an unknown mandatory preservation condition remains unconfirmed. Supply Evidence on the new revision. If a previously closed Finding's subject changed, establish that its closure is still valid; if an accepted independent subject did not change, explain continued applicability rather than replaying all history.
5. Propose SubmitRemediation with the pre-pass residual, changes, resolutions and Evidence. The Executor proposes closure; it does not confirm it. Handoff to assigned CorrectionReview, then end the operation.

## Reviewer: CorrectionReview

**Entry:** assigned operation, submitted correction ResultRevision, immutable original Findings and applicable Evidence. This operation has no findings-opening permission.

1. Verify the supplied pre-pass residual against the frozen record, not the Executor's count.
2. For each attempted correction, use the original condition. Confirm or reject closure with attributable Evidence. Independently check necessary affected existing properties and effects; classify the actual assessment under [DC07/DC08/DC14](../../../../language/decisions/INDEX.en.md). Never use a discovered new unrelated effect to open a new FindingsWindow or alter the original Finding.
3. Ensure earlier closures remain applicable on their current subjects. A Finding closed against an unmodified accepted preparation artifact is not automatically invalid merely because the execution artifact changed; an affected closure needs current Evidence.
4. Compute the remaining set from confirmed closures, including any earlier closure that no longer holds. The residual classification [DC15](../../../../language/decisions/INDEX.en.md) has closed actions: empty → original DoD; strict nonempty decrease with preserved earlier closures → request authorized repeat; otherwise → NonAcceptance or denial under existing rules. Do not declare a next pass based only on a smaller count. Keep the original IDs and meanings. Record exactly what was reviewed and what remains unknown.
5. Return the correct disposition:

| Condition | Decision to present; authority remains with host |
|---|---|
| Empty residual, closures supported | Evaluate original DoD; no repeat |
| Nonempty strict subset and preserved prior closures | Grounded eligibility for C10 / E11 |
| Equal, incomparable or increased set, or returned closure | C26 / E27; another pass is not authorized |
| Alleged closure has no applicable Evidence | Do not close that Finding; evaluate the actual supported residual |
| Finding meaning/closure criteria changed | Do not validate a repeat on the altered obligation |

A rejected correction can remain tied to the same Finding if it fails the original corrected-state requirement or its applicable original invariants. A newly discovered unrelated issue cannot be disguised as the same Finding. After final Freeze, a failed original DoD is NonAcceptance, not an open-ended authorization to repair anything.

## Executor: repeated RemediationPass

Require an actually recorded C10/E11 authorization for the specific residual/review/result. A private calculation that the set shrank is not permission. Work only on the remaining authorized Findings; preserve earlier closures and the original Contract.

If the route is denied, do not reset it through another agent, package, register, equivalent Task, or relabelled first pass. Customer may decide actor assignment where authorized; that does not erase this rule.

## Worked set examples

`{F1,F2} → {F2}` supports a repeat only with current closure Evidence and host authorization.

`{F2} → {F2}` supports no repeat, however much work was attempted.

`{F2} → {F1}` has the same count but is not a subset; it does not progress.

`{F1,F2} → {}` leads to original DoD evaluation, never automatic Acceptance based only on the register.

There is no numerical retry budget in this skill. The finite-decrease rule bounds allowed review loops for a finite list but not the duration of one pass.
