# Shared gates inherited by every ActivityTemplate

These are reusable subject-library gate clauses grounded in `twill-activity` 2.0.0. They are **not** another WorkProtocol or new Twill states. Each template adds its explicitly identified subject clauses. The effective gate is the union of the shared clauses listed for that gate and the current template's clauses, concretized for the immediate Activity during Preparation.

`mechanical`, `semantic`, and `joint` denote VerificationMethod kinds. An Executor may collect facts and self-checks. The designated Reviewer makes semantic decisions; the actual Harness validates permitted state changes and records them. A table row never issues its own Admission or Acceptance. No Role receives extra authority from a template.

All criterion Evidence binds to the input/Result revisions it actually observed. Questions and WorkSteps do not prove criteria by their existence. Empty criteria require explicit approved grounds; unresolved information is not empty.

Preparation's own template gate exists before its Work. The draft produced by Preparation becomes an accepted ExecutionPlan only through the inherited Inspection/Remediation/Acceptance route. `FreezeExecutionContract` follows accepted Preparation; Execution still requires its own DoR and Admission. Do not require the event Admission in the predicates used to decide that event.

## Gate clauses

## Preparation.DoR

<a id="C-PDOR1"></a>
### C-PDOR1

- **Obligation:** Assigned Task / Activity
- **Condition:** Goal, Scope, selected ActivityTemplate, recorded Role/state and the source of decisions can be read. Admission is issued after DoR evaluation, not a criterion that assumes its own success.
- **Method (joint):** Resolve authoritative records; assess sufficiency for preparing this Activity.
- **Evidence:** Assignment, state and goal/template refs.
- **Evaluator:** Harness for recorded facts; Reviewer for meaning.
<a id="C-PDOR2"></a>
### C-PDOR2

- **Obligation:** Applicable inputs
- **Condition:** Inputs needed to plan this Activity have known identity and status. Outputs of this Activity are not required prematurely; missing is not approved empty.
- **Method (joint):** Check input refs and distinguish required planning inputs from later subject outputs.
- **Evidence:** Input inventory, unresolved conditions and any explicit empty-set approval.
- **Evaluator:** Harness for recorded facts; Reviewer for meaning.

## Preparation.DoD

<a id="C-PDOD1"></a>
### C-PDOD1

- **Obligation:** Twill R04/R23
- **Condition:** The immediate proposed execution Contract and ExecutionPlan define Result, Scope, concrete Execution DoR/DoD, VerificationMethods, WorkSteps and justified SMARFit without a mandatory T.
- **Method (joint):** Inspect the actual preparation Result and coverage; Reviewer confirms meaning.
- **Evidence:** Plan revision, criteria, S/M/A/R grounds and attributable review.
- **Evaluator:** Harness for recorded facts; Reviewer for meaning.
<a id="C-PDOD2"></a>
### C-PDOD2

- **Obligation:** Twill R14–R18
- **Condition:** Required preparation criteria are confirmed on the submitted preparation revision, mandatory preparation Findings are closed and the required Reviewer decision exists before Acceptance/freeze is registered.
- **Method (joint):** Use twill-activity acceptance procedure; do not self-approve or demand a second general inspection.
- **Evidence:** Applicable criterion Evidence, residual and actual decision/registration refs.
- **Evaluator:** Harness for recorded facts; Reviewer for meaning.

## Execution.DoR

<a id="C-EDOR1"></a>
### C-EDOR1

- **Obligation:** Twill R03–R05
- **Condition:** Preparation is accepted and the corresponding immediate ExecutionPlan/Contract is frozen, identifiable and assigned to this Activity.
- **Method (joint):** Read the actual accepted preparation/freeze records; a drafted plan is not accepted.
- **Evidence:** Acceptance/freeze and contract/plan refs.
- **Evaluator:** Harness for recorded facts; Reviewer for meaning.
<a id="C-EDOR2"></a>
### C-EDOR2

- **Obligation:** Applicable input conditions
- **Condition:** Required inputs and capabilities are currently available at the stated revisions and authorized scope, with applicable Evidence. Previous Acceptance is not a substitute for current readiness.
- **Method (joint):** Read/check only readiness facts needed now; preserve semantic decisions where applicable.
- **Evidence:** Input/capability observations and current criterion confirmations.
- **Evaluator:** Harness for recorded facts; Reviewer for meaning.

## Execution.DoD

<a id="C-EDOD1"></a>
### C-EDOD1

- **Obligation:** Twill Result/Evidence
- **Condition:** Actual subject Result and applicable Evidence are identified; mandatory product/method criteria and the Goal are supported on that revision with stated limits.
- **Method (joint):** Evaluate the planned methods, not artifact presence alone or a new blanket audit.
- **Evidence:** ResultRevision, input bindings, criteria observations and semantic Goal judgment.
- **Evaluator:** Harness for recorded facts; Reviewer for meaning.
<a id="C-EDOD2"></a>
### C-EDOD2

- **Obligation:** Twill R14–R18
- **Condition:** All applicable DoD criteria have the required positive confirmations and OutstandingFindings is empty. Reviewer does not withhold for optional improvement; actual Harness records determine Acceptance/Handoff.
- **Method (joint):** Use the inherited twill-activity decisions and permissions through the selected task binding. Saved/read-back files are real task records; they do not invent a missing actor decision.
- **Evidence:** Current residual, decisions and actual receipts where available.
- **Evaluator:** Harness for recorded facts; Reviewer for meaning.

## Shared exception boundary

Use the existing `twill-activity` route for absent DoR, unavailable authorization, stale Evidence, nondecreasing remediation residual and NonAcceptance. A template is not permission to invent a recovery loop, another FindingsWindow, an automatic equivalent Task, or self-registration. No workflow duration guarantee or resource quota is introduced.

Subject ActivityTemplate algorithms govern **Work**, including their authorized internal steps. They do not supersede frozen finding-scoped Remediation. A Reviewer asks the subject questions only within its assigned Inspection or applicable closure criterion. CorrectionReview cannot expand into repeating all template questions.

The A06 and A07 unchanged branches are documented subject outcomes; they do not introduce a `SKIPPED` Twill lifecycle state. The selected branch and actual Reviewer decision must be recorded. Fields called `disposition` describe the result, not mechanical authority.

## Recording binding

Apply twill-activity 2.0.0 work-binding before Work. Independent task files plus addressed notification are valid gate/decision records; existing managed Tasks keep their backend ownership. Admission means actual criteria confirmed under assignment, not a mandatory service receipt.
