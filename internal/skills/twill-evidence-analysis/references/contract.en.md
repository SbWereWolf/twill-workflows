# twill-evidence-analysis — subject Contract clauses

Use [the algorithm](../SKILL.md). The [shared gates](../../../references/common-gates.en.md) and [twill-activity](../../twill-activity/SKILL.md) retain Admission, Inspection, Remediation and Acceptance semantics. The calling Goal binding selects the applicable subject result; it does not create a third Phase.

## Result obligations

<a id="N02-R1"></a>
### N02-R1
The evidence inventory has retrievable identity, provenance, collection scope and completeness status.

<a id="N02-R2"></a>
### N02-R2
Every material claim references observations and states its assumptions and reproducible inference summary, not private reasoning.

<a id="N02-R3"></a>
### N02-R3
Relevant alternative explanations and counterevidence were tested by the agreed method; final claims are reconciled with them.

<a id="N02-R4"></a>
### N02-R4
Negative or unresolved conclusions are not positive proof; incomplete mandatory collection cannot be accepted by relabelling it inconclusive.

## Method obligations

<a id="N02-M1"></a>
### N02-M1
Keep accepted source records immutable; add attributable corrections without silently replacing their meaning.

<a id="N02-M2"></a>
### N02-M2
Select a concrete procedure for sampling, parsing and analysis before execution; do not preselect the desired conclusion.

<a id="N02-M3"></a>
### N02-M3
Recommendations are DeferredProposals unless already authorized; no product/environment repair is implied.

## Four gates

These subject criteria supplement, not replace, the shared Twill gates. A selected segment has a concrete Contract specifying which result obligations it owns. The Goal binding must make segment completion explicit; absent evidence is not an automatic skip.

### Preparation.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N02-PDOR1 | Assigned subject Goal, Scope and the following real input sources are identified: Research questions, scope and relevant source/time boundaries; Accessible primary sources or an accepted evidence dossier; Permitted collection/analysis methods and explicit completeness/uncertainty criteria. | joint | Readable input inventory with revision and authority references; future outputs are not prerequisites. | mechanical facts + assigned Reviewer for meaning |
| N02-PDOR2 | Current Task mechanism, recipient, allowed observations/actions and selected result boundary are known. | joint | Assignment and task-files/backend binding; no new service is required. | existing Task participants |

### Preparation.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N02-PDOD1 | Immediate ExecutionPlan identifies WorkSteps, concrete result, subject inputs, methods and evidence for the selected Goal; SMARFit is grounded without mandatory T. | semantic | Proposed plan, concrete DoR/DoD and Reviewer decision through twill-activity. | Reviewer |
| N02-PDOD2 | The methods needed by the subject obligations are executable with actual capabilities; essential unknowns and permitted outcome qualifications are explicit. | joint | Method/source references and exact effects/limitations; no fictitious commands. | mechanical facts + Reviewer |

### Execution.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N02-EDOR1 | Accepted Preparation and the frozen current execution Contract are available; the selected input revisions still satisfy the planned prerequisites. | joint | Actual decisions, identities and Admission in the established Task materials. | existing Task mechanism + Reviewer where semantic |
| N02-EDOR2 | Required input access, observation facilities and any explicitly authorized external effects are available now. | joint | Current readback and action prerequisites, not assumed access. | authorized mechanical checker + applicable authority |

### Execution.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N02-EDOD1 | The evidence inventory has retrievable identity, provenance, collection scope and completeness status. | joint | ResultRevision, obligation N02-R1, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N02-EDOD2 | Every material claim references observations and states its assumptions and reproducible inference summary, not private reasoning. | joint | ResultRevision, obligation N02-R2, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N02-EDOD3 | Relevant alternative explanations and counterevidence were tested by the agreed method; final claims are reconciled with them. | joint | ResultRevision, obligation N02-R3, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N02-EDOD4 | Negative or unresolved conclusions are not positive proof; incomplete mandatory collection cannot be accepted by relabelling it inconclusive. | joint | ResultRevision, obligation N02-R4, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |

## Inspection of the subject Result

Verify actual Goal achievement and evidence applicability, not just fields. Reject unsupported positive claims, omitted mandatory coverage and unauthorized effects. A negative external-subject verdict is distinct from a defective assessment report. Apply only the original accepted obligations in CorrectionReview.

## Result payload

Attach subject artifacts to the existing Twill Result with: identity/input revisions; selected subject goal/segment; outputs and exact locators; method/observations; obligation-to-evidence map; actual semantic decisions; applicability limits; actual effects and unresolved exceptions. These are record conventions, not an API.

## Limits
Collection and analysis may be separate Activity instances when their accepted boundary is required by the Task Goal. This is selected by the composition, not a route chosen by this subject.
