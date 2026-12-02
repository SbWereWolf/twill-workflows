# Twill invariants — R01–R29

The following stable definitions are retained from the corrected Twill 2.4.0 baseline. They are normative; conditional profile rules remain conditional. The catalogue of Task Goals and ActivityTypes is not part of the language.

| ID | Effective invariant |
|---|---|
| R01 | Each Activity has Preparation followed by Execution; both use WorkProtocol. No recursive or third Phase. |
| R02 | **Customer-corrected:** ActivityType and sequence are supplied by the selected process/Task, not a closed Twill catalogue. The skill cannot impose ten Activities or change WorkProtocol per type. |
| R03 | Every Phase has DoR. Admission requires the applicable mechanical and semantic confirmations; absent data differs from an explicitly approved empty set. |
| R04 | Preparation DoD requires the immediate execution Contract/ExecutionPlan, concrete Execution DoR/DoD, methods and SMARFit. Preparation's own criteria already exist; they do not require another Preparation. |
| R05 | Frozen Contract, DoD and verification expectations cannot change during Execution. C13 freezes the accepted execution contract before its Admission; R05 does not create an edit window between acceptance and admission. Conforming technical choices remain available. |
| R06 | An approved RequirementsBaseline freezes Requirement and GoalCondition together. A later discovery may refute applicability but cannot silently restate accepted obligations. The TO-BE/AS-IS naming is a selected profile, not a language precondition. |
| R07 | One FindingsRegister belongs to the whole Activity and survives Phase, AgentInstance and Session changes. |
| R08 | Primary Preparation Inspection owns initial Finding formation. After its Freeze, only closure statuses and Evidence may change. |
| R09 | Primary Execution Inspection owns the one joint reopening for Executor and Reviewer; final Freeze follows it. There is no third window or per-actor reopening entitlement. |
| R10 | Frozen Finding ID, violated obligation, meaning, applicability and closure criterion are immutable. A later joint window can add new Findings but cannot rewrite these fields of existing ones. |
| R11 | Remediation changes only registered Findings and strictly necessary dependencies whose causal relation is justified. An ID label alone is not semantic authorization. |
| R12 | First RemediationPass needs the applicable frozen nonempty residual and authorization. A repeat needs reviewed `∅ ≠ U_next ⊊ U_prev`, with earlier closures preserved on the applicable current result. Empty residual leads to DoD evaluation. Equal/incomparable residual permits no repeat. |
| R13 | CorrectionReview assesses original closure conditions and necessary affected invariants. It does not perform another general Inspection or form new mandatory Findings. |
| R14 | Acceptance needs applicable confirmations of original DoD and empty OutstandingFindings. With all required confirmations, withholding for optional improvement is forbidden. |
| R15 | Empty/closed Findings alone do not prove DoD. Unfulfilled original DoD yields NonAcceptance without another findings package or a hidden repair route. |
| R16 | Harness checks facts, authority and presence of required semantic decisions. An attributable Reviewer judgment with Evidence is needed for semantic criteria; structural validity does not establish it. |
| R17 | Task-recorded Handoff plus its addressed notification is the only work transfer between Roles/Sessions. A user/role message or available question tool is an allowed part of that Handoff, not a parallel conversation. No unrecorded negotiation or scope-changing side channel. |
| R18 | Handoff identifies work address, Contract, input/Result revisions, Evidence, decisions, residual and authorized continuation. Submitted and accepted dispositions are distinct. |
| R19 | DeferredProposal does not become a Finding, DoD or Scope change without separately authorized work. Backlog registration does not launch work. |
| R20 | First confirmed ScopeDeviation receives one specific CorrectionDirective. Failed technical correction is not automatically deviation. |
| R21 | After repeated confirmed ScopeDeviation, the defined offending reversible changes are reverted through authorized means and Customer decides `keep` or `replace`. No automatic replacement or continuation without that decision. |
| R22 | Reassignment preserves contracts, findings, windows, history and denial of repeat. Role permissions remain distinct. |
| R23 | ExecutionPlan requires S/M/A/R, not T. Pace derives from evidenced WorkSteps; Customer owns ScheduleExpectation. Neither progress reporting nor scheduling silently alters DoD. |
| R24 | Evidence applies only to identified result/inputs and conditions. Substantive changes require re-establishing applicability; old successful checks cannot prove an unrelated current revision. |
| R25 | The same model may occupy both Roles in separate assigned Operations/contexts, but Executor output is not its own independent Reviewer decision. Context isolation must be provided by the environment, not claimed by changing headings. |
| R26 | No bypass through renaming/splitting Findings, another package, actor change, automatic equivalent Task or a different label for an unsuccessful repeat. |
| R27 | Work with external effects must identify and observe the external state. A lost response requires establishing the effect before repeating. This applies when relevant; Integration/Publication/Adoption are examples, not mandatory ActivityTypes. |
| R28 | **Conditional profile rule:** a RED check fails because the new required behavior is absent, not because the check/environment is broken. Existing behavior must not be artificially broken to produce RED. It is not a universal Twill gate. |
| R29 | ActivityTemplate supplies subject results, methods and authorized skips, not new Roles, findings windows or an alternate protocol. |


## Interpretative dependencies, not alternative invariants

The exact R definitions above remain unchanged. Apply [decision closure and preservation](policies/DECISION-POLICY.en.md), [factual basis](policies/UNDERSTANDING.en.md), [composition](policies/COMPOSITION.en.md), [delivery](policies/DELIVERY.en.md) and [recording](RECORDING.en.md). These existing Customer-authorized policies are part of this language release. They do not retroactively modify frozen work.

- TO-BE/AS-IS understanding is mandatory for Task Goals under the factual-basis policy, but is not a command to create two fictional Activities for every Task.
- A01–A10, N01–N12, DC01–DC37, outcome/action labels, schemas, CLI names and file fields are profile/serialization identifiers, not additions to G01–G55 or new state authority.
- Files and messages suffice for independently managed work. A missing special server is not missing permission or a missing communication mechanism.
- These rules bound permitted correction loops, not elapsed time inside an Operation. No new timeout, retry quota or forced replacement is introduced.
- Unknown rollback feasibility, missing evidence or unconfirmed Customer consent must remain explicit. No universal numerical estimator for 3% performance uncertainty is supplied by the language.
- After final Freeze, a new mandatory failure prevents Acceptance; no automatic new window, equivalent Task or hidden repair route exists.
