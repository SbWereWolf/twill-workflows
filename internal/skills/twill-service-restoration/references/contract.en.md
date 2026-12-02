# twill-service-restoration — subject Contract clauses

Use [the algorithm](../SKILL.md). The [shared gates](../../../references/common-gates.en.md) and [twill-activity](../../twill-activity/SKILL.md) retain Admission, Inspection, Remediation and Acceptance semantics. The calling Goal binding selects the applicable subject result; it does not create a third Phase.

## Result obligations

<a id="N10-R1"></a>
### N10-R1
Current impact and the target restoration predicates are explicit and bound to the actual service.

<a id="N10-R2"></a>
### N10-R2
Applied measures remain within incident authority; actual effects and communication are recorded.

<a id="N10-R3"></a>
### N10-R3
Recovery is observed through user/service paths over the agreed observation conditions, not just process status.

<a id="N10-R4"></a>
### N10-R4
Residual degradation and unresolved causes are disclosed; post-incident improvement is separate work.

## Method obligations

<a id="N10-M1"></a>
### N10-M1
Prioritize the authorized restoration objective; do not expand mitigation into redesign or indefinite causal research.

<a id="N10-M2"></a>
### N10-M2
Do not bypass Twill authority because work is urgent; existing emergency authorization can satisfy required conditions without a fictional new approval.

<a id="N10-M3"></a>
### N10-M3
Limit state-changing actions to the authorized target and inspect partial effects before replay.

## Four gates

These subject criteria supplement, not replace, the shared Twill gates. A selected segment has a concrete Contract specifying which result obligations it owns. The Goal binding must make segment completion explicit; absent evidence is not an automatic skip.

### Preparation.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N10-PDOR1 | Assigned subject Goal, Scope and the following real input sources are identified: Incident/service identity and current reported impact; Required restored service predicates and authorized operational scope; Known runbooks, telemetry and action permissions; recovery constraints. | joint | Readable input inventory with revision and authority references; future outputs are not prerequisites. | mechanical facts + assigned Reviewer for meaning |
| N10-PDOR2 | Current Task mechanism, recipient, allowed observations/actions and selected result boundary are known. | joint | Assignment and task-files/backend binding; no new service is required. | existing Task participants |

### Preparation.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N10-PDOD1 | Immediate ExecutionPlan identifies WorkSteps, concrete result, subject inputs, methods and evidence for the selected Goal; SMARFit is grounded without mandatory T. | semantic | Proposed plan, concrete DoR/DoD and Reviewer decision through twill-activity. | Reviewer |
| N10-PDOD2 | The methods needed by the subject obligations are executable with actual capabilities; essential unknowns and permitted outcome qualifications are explicit. | joint | Method/source references and exact effects/limitations; no fictitious commands. | mechanical facts + Reviewer |

### Execution.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N10-EDOR1 | Accepted Preparation and the frozen current execution Contract are available; the selected input revisions still satisfy the planned prerequisites. | joint | Actual decisions, identities and Admission in the established Task materials. | existing Task mechanism + Reviewer where semantic |
| N10-EDOR2 | Required input access, observation facilities and any explicitly authorized external effects are available now. | joint | Current readback and action prerequisites, not assumed access. | authorized mechanical checker + applicable authority |

### Execution.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N10-EDOD1 | Current impact and the target restoration predicates are explicit and bound to the actual service. | joint | ResultRevision, obligation N10-R1, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N10-EDOD2 | Applied measures remain within incident authority; actual effects and communication are recorded. | joint | ResultRevision, obligation N10-R2, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N10-EDOD3 | Recovery is observed through user/service paths over the agreed observation conditions, not just process status. | joint | ResultRevision, obligation N10-R3, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N10-EDOD4 | Residual degradation and unresolved causes are disclosed; post-incident improvement is separate work. | joint | ResultRevision, obligation N10-R4, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |

## Inspection of the subject Result

Verify actual Goal achievement and evidence applicability, not just fields. Reject unsupported positive claims, omitted mandatory coverage and unauthorized effects. A negative external-subject verdict is distinct from a defective assessment report. Apply only the original accepted obligations in CorrectionReview.

## Result payload

Attach subject artifacts to the existing Twill Result with: identity/input revisions; selected subject goal/segment; outputs and exact locators; method/observations; obligation-to-evidence map; actual semantic decisions; applicability limits; actual effects and unresolved exceptions. These are record conventions, not an API.

## Limits
A failed restoration is not accepted as a successful incident Task merely because analysis was thorough. A cause report belongs to a different Goal.
