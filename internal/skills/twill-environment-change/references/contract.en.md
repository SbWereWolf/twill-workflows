# twill-environment-change — subject Contract clauses

Use [the algorithm](../SKILL.md). The [shared gates](../../../references/common-gates.en.md) and [twill-activity](../../twill-activity/SKILL.md) retain Admission, Inspection, Remediation and Acceptance semantics. The calling Goal binding selects the applicable subject result; it does not create a third Phase.

## Result obligations

<a id="N09-R1"></a>
### N09-R1
Current target identity and readiness are established before effects, including partial prior work.

<a id="N09-R2"></a>
### N09-R2
Only authorized actions are applied to the stated target; effects and interruption status are recorded.

<a id="N09-R3"></a>
### N09-R3
Desired-state predicates and required preservation checks hold on the actual changed state.

<a id="N09-R4"></a>
### N09-R4
Rollback/recovery and unknown effects are distinguished from successful achievement; no blind repeated application.

## Method obligations

<a id="N09-M1"></a>
### N09-M1
Generic writable paths or credentials do not authorize destructive action; derive action scope from actual assignment.

<a id="N09-M2"></a>
### N09-M2
Inspect current state before every supported retry; do not use unknown partial state as permission to replay.

<a id="N09-M3"></a>
### N09-M3
Use existing change/recovery owners; preserve unrelated work and perform only contracted backup/restore steps, without inventing an extra platform.

## Four gates

These subject criteria supplement, not replace, the shared Twill gates. A selected segment has a concrete Contract specifying which result obligations it owns. The Goal binding must make segment completion explicit; absent evidence is not an automatic skip.

### Preparation.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N09-PDOR1 | Assigned subject Goal, Scope and the following real input sources are identified: Explicit desired-state predicates and preservation constraints; Identified authorized target, current state and applicable action owner; Actual application/check/recovery methods and permissions. | joint | Readable input inventory with revision and authority references; future outputs are not prerequisites. | mechanical facts + assigned Reviewer for meaning |
| N09-PDOR2 | Current Task mechanism, recipient, allowed observations/actions and selected result boundary are known. | joint | Assignment and task-files/backend binding; no new service is required. | existing Task participants |

### Preparation.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N09-PDOD1 | Immediate ExecutionPlan identifies WorkSteps, concrete result, subject inputs, methods and evidence for the selected Goal; SMARFit is grounded without mandatory T. | semantic | Proposed plan, concrete DoR/DoD and Reviewer decision through twill-activity. | Reviewer |
| N09-PDOD2 | The methods needed by the subject obligations are executable with actual capabilities; essential unknowns and permitted outcome qualifications are explicit. | joint | Method/source references and exact effects/limitations; no fictitious commands. | mechanical facts + Reviewer |

### Execution.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N09-EDOR1 | Accepted Preparation and the frozen current execution Contract are available; the selected input revisions still satisfy the planned prerequisites. | joint | Actual decisions, identities and Admission in the established Task materials. | existing Task mechanism + Reviewer where semantic |
| N09-EDOR2 | Required input access, observation facilities and any explicitly authorized external effects are available now. | joint | Current readback and action prerequisites, not assumed access. | authorized mechanical checker + applicable authority |

### Execution.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N09-EDOD1 | Current target identity and readiness are established before effects, including partial prior work. | joint | ResultRevision, obligation N09-R1, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N09-EDOD2 | Only authorized actions are applied to the stated target; effects and interruption status are recorded. | joint | ResultRevision, obligation N09-R2, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N09-EDOD3 | Desired-state predicates and required preservation checks hold on the actual changed state. | joint | ResultRevision, obligation N09-R3, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N09-EDOD4 | Rollback/recovery and unknown effects are distinguished from successful achievement; no blind repeated application. | joint | ResultRevision, obligation N09-R4, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |

## Inspection of the subject Result

Verify actual Goal achievement and evidence applicability, not just fields. Reject unsupported positive claims, omitted mandatory coverage and unauthorized effects. A negative external-subject verdict is distinct from a defective assessment report. Apply only the original accepted obligations in CorrectionReview.

## Result payload

Attach subject artifacts to the existing Twill Result with: identity/input revisions; selected subject goal/segment; outputs and exact locators; method/observations; obligation-to-evidence map; actual semantic decisions; applicability limits; actual effects and unresolved exceptions. These are record conventions, not an API.

## Limits
Changing an environment is not the same as deploying a published release, nor as code-level Twill Remediation. Goal compositions select the exact state and ownership.
