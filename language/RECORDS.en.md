# Records, resumption and host capability boundary

This file defines **packaging conventions**, not additional Twill entities, states, commands or a host API. Templates are portable examples; map them to actual host records without changing their meanings. All template values must be filled or explicitly inapplicable before use. `null`/missing does not mean an approved empty list.

## Revision references

Represent an artifact reference by `{id, revision, uri}` with optional `sha256` for bytes. Resolve a relative `uri` from the work root explicitly provided with the assignment, not from an assumed container location. External object IDs/versions may be used where hashes are inappropriate. Do not guess missing versions. Hashes establish byte identity, not semantic quality or authenticity of a host decision.

For the included standalone example Handoff, `work_root: .` denotes the directory containing that Handoff and its copied input snapshots. Other hosts must state their base explicitly. A template field such as `criterion_shape` is authoring guidance: instantiate actual criteria, then remove that guide field. In `review.json`, fill the section for the chosen review kind and omit or mark the other section inapplicable; never manufacture correction facts for an Inspection.

Record criteria with stable IDs, obligation references, observable conditions, required method kind(s), VerificationMethod references and Evidence requirements. An approved empty set needs an explicit approval reference/grounds; it is not inferred from missing fields. A fully confirmed empty DoD is possible only where the Contract explicitly approves it; the Reviewer still must not invent work to fill it.

## Minimal input by operation

| Operation | Needed now | Not required prematurely |
|---|---|---|
| Preparation Work | Task/Activity Goal, Scope, preparation template/Contract, inputs needed for preparation, Role assignment, preparation Admission | Future execution Result; requirements/tests that this Activity creates |
| Execution Work | Accepted Preparation, frozen execution Contract/plan, execution Admission, relevant inputs, resume position | Results of later Activities |
| Inspection | Assigned Reviewer, immutable Submission, criteria, inputs/Evidence, authorized window and register | Already-corrected result |
| Remediation | Assigned Executor, frozen Findings/residual, subject revision, first-pass authority or repeat event | Evidence that corrections have already succeeded |
| CorrectionReview | Assigned Reviewer, original Findings, before/after revisions, attempted resolutions, Evidence | New findings window |
| DoD evaluation | Original DoD, applicable confirmations, current residual and result | Another general Inspection |
| Customer continuation | Repeated-deviation record, first directive and actual reversal facts where applicable | Preselected replacement |

Recorded state names are those of Twill: `WAITING_FOR_DOR`, `WORK`, `SUBMITTED`, `INSPECTION`, `FINDINGS_FROZEN`, `REMEDIATION`, `CORRECTION_REVIEW`, `DOD_VALIDATION`, `ACCEPTED`, `NOT_ACCEPTED`, `HANDOFF_COMMITTED`. Do not invent transitions solely to keep moving. Waiting for a missing capability is a reported limitation, not a new domain state.

## Draft, decision, and recording

Read [work binding](RECORDING.en.md) before subject work. `template` is unfilled; `proposed` awaits a real decision; `recorded` means the authorized fact was actually written/read back using the selected mechanism. These are serialization labels, not new lifecycle states.

For a task-files binding, role assignment comes from the actual task/user instructions. Criteria and attributed decisions are preserved in the task root. A record's URI/revision plus successful readback identifies its recording; no API receipt is required. `registration_receipt_ref` can reference that file-recording evidence. A script/agent carrying out the clerical write does not become the author of another Role's decision. The notification to the next role or Customer is part of the Handoff; do not prohibit it as direct chat.

For a managed Task, the configured public owner records state and releases/acquires ownership as required. A file cannot replace that mandatory operation. Do not copy backend state to bypass it. Twill command names are not executable CLI/API calls.

## Handoff conventions

Handoff identifies address, sender/recipient, Contract, input/Result revisions, applicable Evidence, decisions, register/window/remainder and permitted continuation. Preserve the actual result before notifying the recipient. Use an available question tool when a decision is needed; an addressed ordinary message is a valid transport. Do not claim the recipient read the notification without evidence or require acknowledgment where the process does not.

`requested_continuation` expresses intent; `authorized_continuation` cites an actual permitted decision. Receiving a Handoff does not grant a different Role automatically. A CheckResult may be `undetermined`; recording it does not convert it to confirmed. A saved plan still awaiting Reviewer decision is proposed, whereas an actual Reviewer decision recorded in files need not be labelled forever proposed.

## Complete records, not ceremonial verbosity

Use all applicable semantic fields from the templates: obligations, conditions, methods, versions, evidence, actors and decisions. A field may resolve to an existing artifact rather than repeat its text. Omit optional/inapplicable fields with explicit grounds, not missing obligations. The exact JSON spelling is a packaging convention; different serialization can express the same complete record. Validators only establish the shape they actually check. Never abbreviate a criterion into a slogan without a resolvable obligation/method.

For snapshots, Git references, version-fixture changes and question IDs use [the worked examples](examples/RECORDING.en.md). No source rule prohibited these mechanisms.

## Meaning remains a review obligation

Scripts here can inspect set inclusion, required keys, hashes and local links. They cannot authenticate actor identity, prove Customer understanding, establish Scope relevance of arbitrary diffs, or evaluate Goal sufficiency. The evaluator fixture checks treat explicitly supplied semantic decisions as givens; they are not semantic reviewers.

## Mandatory material conclusion reference

For every materially relied-upon observation, the existing Result, Evidence, Review or Handoff must contain or resolve to the [complete decision chain](policies/DECISION-POLICY.en.md): original obligation, actual revision, observation, evidence/absence, classification, role-authorized action, actual effect or pending reason, and permitted continuation. [Example record shape](records/material-decision.template.json) is only a packaging convention. `pending` and `undetermined` are never assumed to be `confirmed` or `accepted`.
