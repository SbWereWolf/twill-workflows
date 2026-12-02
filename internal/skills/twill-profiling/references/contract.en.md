# twill-profiling — subject Contract clauses

Use [the algorithm](../SKILL.md). The [shared gates](../../../references/common-gates.en.md) and [twill-activity](../../twill-activity/SKILL.md) retain Admission, Inspection, Remediation and Acceptance semantics. The calling Goal binding selects the applicable subject result; it does not create a third Phase.

## Result obligations

<a id="N08-R1"></a>
### N08-R1
Measurements retain raw data, units, repetitions and subject/workload/environment identity.

<a id="N08-R2"></a>
### N08-R2
Comparisons account for controlled variables, warm-up, observer effects and actual sampling uncertainty.

<a id="N08-R3"></a>
### N08-R3
Claims are supported by declared calculations and independent/repeated confirmation or are explicitly refuted/unresolved.

<a id="N08-R4"></a>
### N08-R4
Final recommendations agree with confirmation outcomes and remain proposals; missing capture is not measured performance.

## Method obligations

<a id="N08-M1"></a>
### N08-M1
Do not import A06's 3% requirement or single-optimization policy: this Task determines its own measurement requirements.

<a id="N08-M2"></a>
### N08-M2
No persistent code/configuration/instrumentation changes; use existing authorized observation or a separately authorized sandbox.

<a id="N08-M3"></a>
### N08-M3
Do not discard inconvenient samples silently, compare different workloads as equivalent or claim speed from code size.

## Four gates

These subject criteria supplement, not replace, the shared Twill gates. A selected segment has a concrete Contract specifying which result obligations it owns. The Goal binding must make segment completion explicit; absent evidence is not an automatic skip.

### Preparation.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N08-PDOR1 | Assigned subject Goal, Scope and the following real input sources are identified: Subject revision, workload and required metrics; Authorized read-only measurement tools and controlled environment; Comparison/uncertainty method and limits defined for this measurement task. | joint | Readable input inventory with revision and authority references; future outputs are not prerequisites. | mechanical facts + assigned Reviewer for meaning |
| N08-PDOR2 | Current Task mechanism, recipient, allowed observations/actions and selected result boundary are known. | joint | Assignment and task-files/backend binding; no new service is required. | existing Task participants |

### Preparation.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N08-PDOD1 | Immediate ExecutionPlan identifies WorkSteps, concrete result, subject inputs, methods and evidence for the selected Goal; SMARFit is grounded without mandatory T. | semantic | Proposed plan, concrete DoR/DoD and Reviewer decision through twill-activity. | Reviewer |
| N08-PDOD2 | The methods needed by the subject obligations are executable with actual capabilities; essential unknowns and permitted outcome qualifications are explicit. | joint | Method/source references and exact effects/limitations; no fictitious commands. | mechanical facts + Reviewer |

### Execution.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N08-EDOR1 | Accepted Preparation and the frozen current execution Contract are available; the selected input revisions still satisfy the planned prerequisites. | joint | Actual decisions, identities and Admission in the established Task materials. | existing Task mechanism + Reviewer where semantic |
| N08-EDOR2 | Required input access, observation facilities and any explicitly authorized external effects are available now. | joint | Current readback and action prerequisites, not assumed access. | authorized mechanical checker + applicable authority |

### Execution.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N08-EDOD1 | Measurements retain raw data, units, repetitions and subject/workload/environment identity. | joint | ResultRevision, obligation N08-R1, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N08-EDOD2 | Comparisons account for controlled variables, warm-up, observer effects and actual sampling uncertainty. | joint | ResultRevision, obligation N08-R2, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N08-EDOD3 | Claims are supported by declared calculations and independent/repeated confirmation or are explicitly refuted/unresolved. | joint | ResultRevision, obligation N08-R3, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N08-EDOD4 | Final recommendations agree with confirmation outcomes and remain proposals; missing capture is not measured performance. | joint | ResultRevision, obligation N08-R4, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |

## Inspection of the subject Result

Verify actual Goal achievement and evidence applicability, not just fields. Reject unsupported positive claims, omitted mandatory coverage and unauthorized effects. A negative external-subject verdict is distinct from a defective assessment report. Apply only the original accepted obligations in CorrectionReview.

## Result payload

Attach subject artifacts to the existing Twill Result with: identity/input revisions; selected subject goal/segment; outputs and exact locators; method/observations; obligation-to-evidence map; actual semantic decisions; applicability limits; actual effects and unresolved exceptions. These are record conventions, not an API.

## Limits
Baseline, experiment and report can be separate instances selected by a Goal to preserve just-in-time planning and accepted evidence boundaries.
