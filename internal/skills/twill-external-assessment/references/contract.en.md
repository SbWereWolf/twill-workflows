# twill-external-assessment — subject Contract clauses

Use [the algorithm](../SKILL.md). The [shared gates](../../../references/common-gates.en.md) and [twill-activity](../../twill-activity/SKILL.md) retain Admission, Inspection, Remediation and Acceptance semantics. The calling Goal binding selects the applicable subject result; it does not create a third Phase.

## Result obligations

<a id="N03-R1"></a>
### N03-R1
The actual external subject equals the specified revision; drift is detected before relying on observations.

<a id="N03-R2"></a>
### N03-R2
Conformance mode accounts for each predicate; defect-discovery mode accounts for the agreed inspection scope and justified exclusions.

<a id="N03-R3"></a>
### N03-R3
Each subject defect or negative verdict is supported by reproducible evidence; lack of findings is not proof of universal correctness.

<a id="N03-R4"></a>
### N03-R4
The report separates the external subject verdict from Acceptance of the assessment Task; unknown is accepted only when the original Contract allows it.

## Method obligations

<a id="N03-M1"></a>
### N03-M1
Do not modify the external source, its tests, configuration or working data; observation artifacts are separate.

<a id="N03-M2"></a>
### N03-M2
Assess actual author independence and disclose same-agent limitations rather than inferring independence from Role labels.

<a id="N03-M3"></a>
### N03-M3
Subject defects are payload records about the external object, not automatic Twill Findings that authorize repair of that object.

## Four gates

These subject criteria supplement, not replace, the shared Twill gates. A selected segment has a concrete Contract specifying which result obligations it owns. The Goal binding must make segment completion explicit; absent evidence is not an automatic skip.

### Preparation.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N03-PDOR1 | Assigned subject Goal, Scope and the following real input sources are identified: Fixed external ResultRevision and boundaries/diff; Conformance criteria or bounded defect-discovery programme selected by the Task Goal; Permitted read-only checks, independence requirements and evidence completeness rules. | joint | Readable input inventory with revision and authority references; future outputs are not prerequisites. | mechanical facts + assigned Reviewer for meaning |
| N03-PDOR2 | Current Task mechanism, recipient, allowed observations/actions and selected result boundary are known. | joint | Assignment and task-files/backend binding; no new service is required. | existing Task participants |

### Preparation.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N03-PDOD1 | Immediate ExecutionPlan identifies WorkSteps, concrete result, subject inputs, methods and evidence for the selected Goal; SMARFit is grounded without mandatory T. | semantic | Proposed plan, concrete DoR/DoD and Reviewer decision through twill-activity. | Reviewer |
| N03-PDOD2 | The methods needed by the subject obligations are executable with actual capabilities; essential unknowns and permitted outcome qualifications are explicit. | joint | Method/source references and exact effects/limitations; no fictitious commands. | mechanical facts + Reviewer |

### Execution.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N03-EDOR1 | Accepted Preparation and the frozen current execution Contract are available; the selected input revisions still satisfy the planned prerequisites. | joint | Actual decisions, identities and Admission in the established Task materials. | existing Task mechanism + Reviewer where semantic |
| N03-EDOR2 | Required input access, observation facilities and any explicitly authorized external effects are available now. | joint | Current readback and action prerequisites, not assumed access. | authorized mechanical checker + applicable authority |

### Execution.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N03-EDOD1 | The actual external subject equals the specified revision; drift is detected before relying on observations. | joint | ResultRevision, obligation N03-R1, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N03-EDOD2 | Conformance mode accounts for each predicate; defect-discovery mode accounts for the agreed inspection scope and justified exclusions. | joint | ResultRevision, obligation N03-R2, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N03-EDOD3 | Each subject defect or negative verdict is supported by reproducible evidence; lack of findings is not proof of universal correctness. | joint | ResultRevision, obligation N03-R3, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N03-EDOD4 | The report separates the external subject verdict from Acceptance of the assessment Task; unknown is accepted only when the original Contract allows it. | joint | ResultRevision, obligation N03-R4, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |

## Inspection of the subject Result

Verify actual Goal achievement and evidence applicability, not just fields. Reject unsupported positive claims, omitted mandatory coverage and unauthorized effects. A negative external-subject verdict is distinct from a defective assessment report. Apply only the original accepted obligations in CorrectionReview.

## Result payload

Attach subject artifacts to the existing Twill Result with: identity/input revisions; selected subject goal/segment; outputs and exact locators; method/observations; obligation-to-evidence map; actual semantic decisions; applicability limits; actual effects and unresolved exceptions. These are record conventions, not an API.

## Limits
Conclusive negative product findings can be a successful Task result. Missing mandatory checks are not automatically a valid inconclusive result.
