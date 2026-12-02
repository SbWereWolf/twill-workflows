# twill-sprint-composition — subject Contract clauses

Use [the algorithm](../SKILL.md). The [shared gates](../../../references/common-gates.en.md) and [twill-activity](../../twill-activity/SKILL.md) retain Admission, Inspection, Remediation and Acceptance semantics. The calling Goal binding selects the applicable subject result; it does not create a third Phase.

## Result obligations

<a id="N06-R1"></a>
### N06-R1
Every child Task has one cohesive result and traceable contribution; no unowned obligation or artificial task per edited file.

<a id="N06-R2"></a>
### N06-R2
Each child contract is verifiable and independently scoped; detailed future execution plans are not invented.

<a id="N06-R3"></a>
### N06-R3
Graph endpoints refer to actual planned children, same-Sprint membership is consistent, no cycles/dangling/duplicate edges.

<a id="N06-R4"></a>
### N06-R4
Published Sprint and children match the accepted stable specification; creation is not execution admission or automatic launch.

## Method obligations

<a id="N06-M1"></a>
### N06-M1
Clarify only material Customer ambiguities; no speculative requirements agreement or guessed policy authority.

<a id="N06-M2"></a>
### N06-M2
Decompose by result and dependency, not by stages of a single undeliverable task; shared context has explicit ownership.

<a id="N06-M3"></a>
### N06-M3
Use the real schema and stable intent/alias mapping; incomplete publication is not repaired by silently recreating children.

## Four gates

These subject criteria supplement, not replace, the shared Twill gates. A selected segment has a concrete Contract specifying which result obligations it owns. The Goal binding must make segment completion explicit; absent evidence is not an automatic skip.

### Preparation.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N06-PDOR1 | Assigned subject Goal, Scope and the following real input sources are identified: Initial assignment, Customer clarification and accepted constraints; Task goal catalogue and project conventions; Publication schema/owner/authority when actual Sprint creation is required. | joint | Readable input inventory with revision and authority references; future outputs are not prerequisites. | mechanical facts + assigned Reviewer for meaning |
| N06-PDOR2 | Current Task mechanism, recipient, allowed observations/actions and selected result boundary are known. | joint | Assignment and task-files/backend binding; no new service is required. | existing Task participants |

### Preparation.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N06-PDOD1 | Immediate ExecutionPlan identifies WorkSteps, concrete result, subject inputs, methods and evidence for the selected Goal; SMARFit is grounded without mandatory T. | semantic | Proposed plan, concrete DoR/DoD and Reviewer decision through twill-activity. | Reviewer |
| N06-PDOD2 | The methods needed by the subject obligations are executable with actual capabilities; essential unknowns and permitted outcome qualifications are explicit. | joint | Method/source references and exact effects/limitations; no fictitious commands. | mechanical facts + Reviewer |

### Execution.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N06-EDOR1 | Accepted Preparation and the frozen current execution Contract are available; the selected input revisions still satisfy the planned prerequisites. | joint | Actual decisions, identities and Admission in the established Task materials. | existing Task mechanism + Reviewer where semantic |
| N06-EDOR2 | Required input access, observation facilities and any explicitly authorized external effects are available now. | joint | Current readback and action prerequisites, not assumed access. | authorized mechanical checker + applicable authority |

### Execution.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N06-EDOD1 | Every child Task has one cohesive result and traceable contribution; no unowned obligation or artificial task per edited file. | joint | ResultRevision, obligation N06-R1, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N06-EDOD2 | Each child contract is verifiable and independently scoped; detailed future execution plans are not invented. | joint | ResultRevision, obligation N06-R2, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N06-EDOD3 | Graph endpoints refer to actual planned children, same-Sprint membership is consistent, no cycles/dangling/duplicate edges. | joint | ResultRevision, obligation N06-R3, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N06-EDOD4 | Published Sprint and children match the accepted stable specification; creation is not execution admission or automatic launch. | joint | ResultRevision, obligation N06-R4, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |

## Inspection of the subject Result

Verify actual Goal achievement and evidence applicability, not just fields. Reject unsupported positive claims, omitted mandatory coverage and unauthorized effects. A negative external-subject verdict is distinct from a defective assessment report. Apply only the original accepted obligations in CorrectionReview.

## Result payload

Attach subject artifacts to the existing Twill Result with: identity/input revisions; selected subject goal/segment; outputs and exact locators; method/observations; obligation-to-evidence map; actual semantic decisions; applicability limits; actual effects and unresolved exceptions. These are record conventions, not an API.

## Limits
One Task is not automatically a Sprint. A Sprint specification may be final when that was the requested Goal; native Poise sprint_planning completion requires actual publication/readback.
