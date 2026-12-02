# twill-task-contract-authoring — subject Contract clauses

Use [the algorithm](../SKILL.md). The [shared gates](../../../references/common-gates.en.md) and [twill-activity](../../twill-activity/SKILL.md) retain Admission, Inspection, Remediation and Acceptance semantics. The calling Goal binding selects the applicable subject result; it does not create a third Phase.

## Result obligations

<a id="N05-R1"></a>
### N05-R1
One Task Goal has one bounded result, requirements, applicable DoR/DoD, Scope and verification mapping.

<a id="N05-R2"></a>
### N05-R2
Unknown Customer decisions are not fabricated; classification and dependencies are grounded in actual inputs.

<a id="N05-R3"></a>
### N05-R3
Only coarse future Activity composition is fixed; detailed plans for future Activities are not prewritten.

<a id="N05-R4"></a>
### N05-R4
Published mode binds the reviewed payload to the created object and readback; specification-only mode is not represented as published.

## Method obligations

<a id="N05-M1"></a>
### N05-M1
Ask only material unresolved questions through the actual Customer channel and record answers as decisions, not inferred assent.

<a id="N05-M2"></a>
### N05-M2
Use the existing creation owner and its actual schema; do not invent Task IDs, overwrite raw backend state or start the Task.

<a id="N05-M3"></a>
### N05-M3
A missing creation response requires checking actual state by stable intent before any supported retry; no blind duplicates.

## Four gates

These subject criteria supplement, not replace, the shared Twill gates. A selected segment has a concrete Contract specifying which result obligations it owns. The Goal binding must make segment completion explicit; absent evidence is not an automatic skip.

### Preparation.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N05-PDOR1 | Assigned subject Goal, Scope and the following real input sources are identified: Source assignment and Customer statements/clarifications; Available goal catalogue, project constraints and accepted input identities; Existing task mechanism and explicit creation authority when publication is required. | joint | Readable input inventory with revision and authority references; future outputs are not prerequisites. | mechanical facts + assigned Reviewer for meaning |
| N05-PDOR2 | Current Task mechanism, recipient, allowed observations/actions and selected result boundary are known. | joint | Assignment and task-files/backend binding; no new service is required. | existing Task participants |

### Preparation.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N05-PDOD1 | Immediate ExecutionPlan identifies WorkSteps, concrete result, subject inputs, methods and evidence for the selected Goal; SMARFit is grounded without mandatory T. | semantic | Proposed plan, concrete DoR/DoD and Reviewer decision through twill-activity. | Reviewer |
| N05-PDOD2 | The methods needed by the subject obligations are executable with actual capabilities; essential unknowns and permitted outcome qualifications are explicit. | joint | Method/source references and exact effects/limitations; no fictitious commands. | mechanical facts + Reviewer |

### Execution.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N05-EDOR1 | Accepted Preparation and the frozen current execution Contract are available; the selected input revisions still satisfy the planned prerequisites. | joint | Actual decisions, identities and Admission in the established Task materials. | existing Task mechanism + Reviewer where semantic |
| N05-EDOR2 | Required input access, observation facilities and any explicitly authorized external effects are available now. | joint | Current readback and action prerequisites, not assumed access. | authorized mechanical checker + applicable authority |

### Execution.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N05-EDOD1 | One Task Goal has one bounded result, requirements, applicable DoR/DoD, Scope and verification mapping. | joint | ResultRevision, obligation N05-R1, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N05-EDOD2 | Unknown Customer decisions are not fabricated; classification and dependencies are grounded in actual inputs. | joint | ResultRevision, obligation N05-R2, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N05-EDOD3 | Only coarse future Activity composition is fixed; detailed plans for future Activities are not prewritten. | joint | ResultRevision, obligation N05-R3, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N05-EDOD4 | Published mode binds the reviewed payload to the created object and readback; specification-only mode is not represented as published. | joint | ResultRevision, obligation N05-R4, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |

## Inspection of the subject Result

Verify actual Goal achievement and evidence applicability, not just fields. Reject unsupported positive claims, omitted mandatory coverage and unauthorized effects. A negative external-subject verdict is distinct from a defective assessment report. Apply only the original accepted obligations in CorrectionReview.

## Result payload

Attach subject artifacts to the existing Twill Result with: identity/input revisions; selected subject goal/segment; outputs and exact locators; method/observations; obligation-to-evidence map; actual semantic decisions; applicability limits; actual effects and unresolved exceptions. These are record conventions, not an API.

## Limits
The Customer may request a draft only, but the Poise task_planning goal requires real publication. The composition selects this before Work; it cannot be downgraded after failure.
