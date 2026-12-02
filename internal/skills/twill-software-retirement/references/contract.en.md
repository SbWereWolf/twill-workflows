# twill-software-retirement — subject Contract clauses

Use [the algorithm](../SKILL.md). The [shared gates](../../../references/common-gates.en.md) and [twill-activity](../../twill-activity/SKILL.md) retain Admission, Inspection, Remediation and Acceptance semantics. The calling Goal binding selects the applicable subject result; it does not create a third Phase.

## Result obligations

<a id="N12-R1"></a>
### N12-R1
Retirement scope includes identified consumers and dependencies; unresolved consumers are not presumed absent.

<a id="N12-R2"></a>
### N12-R2
Required migration/preservation/disposal of data is evidenced under actual authority, not implied by shutdown.

<a id="N12-R3"></a>
### N12-R3
The retired capability is no longer reachable through contracted entry paths, and remaining required services still function.

<a id="N12-R4"></a>
### N12-R4
Residual resources, contracts, credentials and owner handoff are explicitly accounted for; absence of a process alone is insufficient.

## Method obligations

<a id="N12-M1"></a>
### N12-M1
Do not treat retirement as blanket permission to delete data, revoke unrelated access or remove shared infrastructure.

<a id="N12-M2"></a>
### N12-M2
Use source inventory plus actual observation; recover or pause only through authorized existing procedures.

<a id="N12-M3"></a>
### N12-M3
Distinguish cessation from temporary outage and reversible disablement from irreversible removal.

## Four gates

These subject criteria supplement, not replace, the shared Twill gates. A selected segment has a concrete Contract specifying which result obligations it owns. The Goal binding must make segment completion explicit; absent evidence is not an automatic skip.

### Preparation.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N12-PDOR1 | Assigned subject Goal, Scope and the following real input sources are identified: Specific component/version/service to retire and cessation Goal; Consumer/dependency inventory, data and access obligations; Actual authority for disabling access, stopping resources and any data disposition. | joint | Readable input inventory with revision and authority references; future outputs are not prerequisites. | mechanical facts + assigned Reviewer for meaning |
| N12-PDOR2 | Current Task mechanism, recipient, allowed observations/actions and selected result boundary are known. | joint | Assignment and task-files/backend binding; no new service is required. | existing Task participants |

### Preparation.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N12-PDOD1 | Immediate ExecutionPlan identifies WorkSteps, concrete result, subject inputs, methods and evidence for the selected Goal; SMARFit is grounded without mandatory T. | semantic | Proposed plan, concrete DoR/DoD and Reviewer decision through twill-activity. | Reviewer |
| N12-PDOD2 | The methods needed by the subject obligations are executable with actual capabilities; essential unknowns and permitted outcome qualifications are explicit. | joint | Method/source references and exact effects/limitations; no fictitious commands. | mechanical facts + Reviewer |

### Execution.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N12-EDOR1 | Accepted Preparation and the frozen current execution Contract are available; the selected input revisions still satisfy the planned prerequisites. | joint | Actual decisions, identities and Admission in the established Task materials. | existing Task mechanism + Reviewer where semantic |
| N12-EDOR2 | Required input access, observation facilities and any explicitly authorized external effects are available now. | joint | Current readback and action prerequisites, not assumed access. | authorized mechanical checker + applicable authority |

### Execution.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N12-EDOD1 | Retirement scope includes identified consumers and dependencies; unresolved consumers are not presumed absent. | joint | ResultRevision, obligation N12-R1, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N12-EDOD2 | Required migration/preservation/disposal of data is evidenced under actual authority, not implied by shutdown. | joint | ResultRevision, obligation N12-R2, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N12-EDOD3 | The retired capability is no longer reachable through contracted entry paths, and remaining required services still function. | joint | ResultRevision, obligation N12-R3, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N12-EDOD4 | Residual resources, contracts, credentials and owner handoff are explicitly accounted for; absence of a process alone is insufficient. | joint | ResultRevision, obligation N12-R4, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |

## Inspection of the subject Result

Verify actual Goal achievement and evidence applicability, not just fields. Reject unsupported positive claims, omitted mandatory coverage and unauthorized effects. A negative external-subject verdict is distinct from a defective assessment report. Apply only the original accepted obligations in CorrectionReview.

## Result payload

Attach subject artifacts to the existing Twill Result with: identity/input revisions; selected subject goal/segment; outputs and exact locators; method/observations; obligation-to-evidence map; actual semantic decisions; applicability limits; actual effects and unresolved exceptions. These are record conventions, not an API.

## Limits
This is an independent Task Goal, not a mandatory final stage of every release. Domain retention and deletion rules come from the assignment, not this skill.
