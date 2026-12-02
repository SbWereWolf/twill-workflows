# Domain events — observed facts

Stable E identifiers originate in CAL/1 and retain the corrected Twill meanings. Events are facts, not commands, API calls or promises. Fields below specify meaningful contents, not mandatory JSON spelling.

| ID | Event | Command | Minimum evidence-bearing content |
|---|---|---|---|
| E01 | TaskRegistered | C01 | Task identity, actual Customer assignment, Goal, Scope and sources |
| E02 | ActivitySequenceApproved | C02 | Task identity, selected Activity identities/types, actual Reviewer decision |
| E03 | PhaseAdmitted | C03 | Phase identity, DoR revision and actual applicable mechanical/semantic confirmations |
| E04 | ResultSubmitted | C04 | Phase, submitting Executor, fixed ResultRevision and Evidence |
| E05 | FindingsWindowOpened | C05 | Activity, initial or joint window, register revision and prior window history |
| E06 | InspectionCompleted | C06 | Submission, original criteria decisions, Findings and actual Reviewer |
| E07 | FindingsFrozen | C07 | Activity/window, immutable register revision and every Finding meaning |
| E08 | RemediationSubmitted | C08 | Pass identity, fixed pre-pass residual, changes, ResultRevision and Evidence |
| E09 | CorrectionsReviewed | C09 | Pass, original closure criteria, prior/new residual, Reviewer decision and Evidence |
| E10 | FindingClosureConfirmed | C09 | Original Finding ID, applicable subject revision and closure Evidence |
| E11 | RemediationRepeatAuthorized | C10 | Actual review, nonempty strict residual decrease, preserved closures and permitted next pass |
| E12 | PhaseAccepted | C11 | Phase, Contract revision, ResultRevision, all DoD confirmations, empty residual and attributed Reviewer |
| E13 | HandoffRegistered | C12 | Handoff identity, sender/recipient, complete saved/read-back references, actually sent notice and permitted continuation; not recipient acknowledgement |
| E14 | ExecutionContractFrozen | C13 | Activity, accepted immediate Contract/plan/criteria revision and actual recording |
| E15 | RequirementsBaselineAccepted | C14 | Task, requirements and GoalConditions revision, sufficiency assessment and real decision |
| E16 | DeferredProposalRegistered | C15 | Independent proposal identity, source and Task link; no current execution authorization |
| E17 | ScopeDeviationConfirmed | C16 | Actual out-of-Scope action, Contract, Evidence and Reviewer; not ordinary technical failure |
| E18 | CorrectionDirectiveIssued | C17 | First confirmed deviation and specific instruction to return to unchanged Scope |
| E19 | RepeatedDeviationConfirmed | C18 | Prior directive, separately proven repeated deviation and pending Customer continuation |
| E20 | OffendingChangesReverted | C19 | Exact authorized reversible changes, before/after states and actual restoration observation |
| E21 | CustomerContinuationDecided | C20 | Actual Customer keep/replace choice, repeated-deviation reference; not generic permission |
| E22 | ActorAssigned | C21 | Role, AgentInstance/Session and permitted resume point with preserved history |
| E23 | ScheduleExpectationUpdated | C22 | Actual Customer expectation and Pace/grounds; original DoD unchanged |
| E24 | EvidenceRecorded | C23 | Criterion, method, input/Result revisions, context, observation and outcome |
| E25 | EvidenceInvalidated | C24 | Prior Evidence and material changed input/result/condition; history retained |
| E26 | ExternalEffectObserved | C25 | Operation/target identity and actual observed effect; not a promised action |
| E27 | NonAcceptanceRecorded | C26 | Phase, unmet original conditions or denied repeat, attributed grounds; no new findings window |

E09 may support several E10 records but no new Finding. E19 never implies replacement; only the actual E21 records Customer choice. E23 does not change E14. Ordinary task-file recording is real; fabricated actors, notices and remote receipts are not. Read [RECORDING](RECORDING.en.md).
