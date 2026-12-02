# Canonical commands, events and transition boundaries

Stable identifiers and English names originate in the supplied CAL/1 documents `03-domain-events.md` and `04-commands.md`, as subsequently corrected for Twill. C02/C14 use the Customer-corrected open catalogue; see [precedence](SOURCE-PRECEDENCE.ru.md). Commands express intentions; events assert completed facts. Neither is an executable API in this skill.

| ID | Command | Authority | Preconditions | Resulting observed event |
|---|---|---|---|---|
| C01 | RegisterTask | Customer; Harness records | Goal, Intent and Scope supplied | E01 TaskRegistered |
| C02 | ApproveActivitySequence | Executor proposes; Reviewer approves; Harness records | Selected Task process supplies Activity types/sequence; detail only immediate work | E02 ActivitySequenceApproved |
| C03 | AdmitPhase | Harness; required Reviewer decisions | Applicable DoR is confirmed; Execution also has accepted Preparation | E03 PhaseAdmitted |
| C04 | SubmitResult | Executor; Harness records | Authorized Work completed for submission; ResultRevision and Evidence fixed | E04 ResultSubmitted |
| C05 | OpenFindingsWindow | Harness | Initial Preparation Inspection or the only joint Execution Inspection | E05 FindingsWindowOpened |
| C06 | CompleteInspection | Reviewer; Harness records | Submitted Result, authorized window, grounded criterion decisions | E06 InspectionCompleted |
| C07 | FreezeFindings | Harness | Permitted window complete; immutable Finding fields identified | E07 FindingsFrozen |
| C08 | SubmitRemediation | Executor; Harness records | Authorized pass on frozen outstanding Findings; revised Result/Evidence supplied | E08 RemediationSubmitted |
| C09 | ReviewCorrections | Reviewer; Harness records | Submitted corrections and original Findings; no new window | E09 CorrectionsReviewed; E10 FindingClosureConfirmed where proved |
| C10 | AuthorizeRemediationRepeat | Harness | Reviewed nonempty strict subset; prior closures remain applicable | E11 RemediationRepeatAuthorized |
| C11 | AcceptPhase | Reviewer confirms semantics; Harness records | Original DoD confirmed on applicable ResultRevision; empty residual | E12 PhaseAccepted |
| C12 | RegisterHandoff | Harness | Authorized transfer record with complete revision references | E13 HandoffRegistered |
| C13 | FreezeExecutionContract | Harness | Preparation accepted; immediate plan and criteria approved | E14 ExecutionContractFrozen |
| C14 | AcceptRequirementsBaseline | Reviewer confirms; Customer owns Goal; Harness records | Applicable requirements-derivation result accepted, sufficient and conditioned; no mandatory ActivityType name | E15 RequirementsBaselineAccepted |
| C15 | RecordDeferredProposal | Executor or Reviewer; Harness records | Separate optional/out-of-Scope subject; no current execution permission | E16 DeferredProposalRegistered |
| C16 | ConfirmScopeDeviation | Reviewer; Harness records | Evidence of actual Scope violation, not merely technical failure | E17 ScopeDeviationConfirmed |
| C17 | IssueCorrectionDirective | Reviewer; Harness records | First confirmed deviation, no prior corresponding directive | E18 CorrectionDirectiveIssued |
| C18 | ConfirmRepeatedDeviation | Reviewer; Harness records | First directive and separately evidenced repeated violation | E19 RepeatedDeviationConfirmed |
| C19 | RevertOffendingChanges | Harness or explicitly authorized actor | Last offending reversible changes identified; no blanket irreversible-effect rollback | E20 OffendingChangesReverted |
| C20 | DecideContinuation | Customer; Harness records | Repeated deviation and actual applicable reversal state known | E21 CustomerContinuationDecided (keep or replace) |
| C21 | AssignActor | Harness from authorized assignment/CustomerDecision | Preserved current work state; repeated-deviation decision if applicable | E22 ActorAssigned |
| C22 | SetScheduleExpectation | Customer; Harness records | Observed Pace or explicit Customer grounds | E23 ScheduleExpectationUpdated |
| C23 | RecordEvidence | Harness from check or attributed judgment | Criterion, method, revision, inputs, actual outcome known | E24 EvidenceRecorded |
| C24 | InvalidateEvidence | Harness | Material result/input/condition change invalidates applicability | E25 EvidenceInvalidated |
| C25 | ObserveExternalEffect | Harness records actual observation | External operation/target identity and observed state known | E26 ExternalEffectObserved |
| C26 | RecordNonAcceptance | Reviewer grounds; Harness records | Original DoD unconfirmed or another correction pass not permitted | E27 NonAcceptanceRecorded |

## Event evidence

E04/E08 bind a submitted ResultRevision and Evidence; E06/E09 bind an attributable Reviewer decision. E10 records a closure on its applicable subject revision. E11 needs the actual residual sets and preserved closures. E12 binds the Contract, ResultRevision, all DoD confirmations and empty residual. E13 identifies sender/recipient and authorized continuation. E19 does not imply replacement; only E21 records Customer's choice. E23 changes timing expectations, not E14. Registration receipts must be observed, not invented by the submitting agent.

## Lifecycle ownership

The canonical transition definitions are in [LIFECYCLE.en.md](LIFECYCLE.en.md). Commands below do not add a second transition table or an alternate state machine.

## Observation versus request

An operation output may request C04 and C12. Record E04/E13 only when their actual action is complete under the selected binding: saved/read-back task record and addressed Handoff notification, or the managed owner. A validator is not an authorizing actor. Use [record conventions](RECORDS.en.md) and [work binding](RECORDING.en.md); absence of a Twill API is not an absent files mechanism.


Full event meanings and minimum evidence: [EVENTS.en.md](EVENTS.en.md). State ownership and transfer distinctions: [LIFECYCLE.en.md](LIFECYCLE.en.md). Authority: [AUTHORITY.en.md](AUTHORITY.en.md).
