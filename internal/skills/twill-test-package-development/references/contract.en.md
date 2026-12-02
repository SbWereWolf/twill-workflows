# twill-test-package-development — subject Contract clauses

Use [the algorithm](../SKILL.md). The [shared gates](../../../references/common-gates.en.md) and [twill-activity](../../twill-activity/SKILL.md) retain Admission, Inspection, Remediation and Acceptance semantics. The calling Goal binding selects the applicable subject result; it does not create a third Phase.

## Result obligations

<a id="N07-R1"></a>
### N07-R1
Every contracted property is covered by a runnable check or an explicitly authorized exclusion.

<a id="N07-R2"></a>
### N07-R2
Expected outcomes are independent of the implementation under test; fixture identity/setup and restoration are documented.

<a id="N07-R3"></a>
### N07-R3
The package demonstrates detection of plausible wrong behavior under approved controls without changing production behavior.

<a id="N07-R4"></a>
### N07-R4
Runs distinguish passing coverage, observed defects, setup failure and incomplete capture; a test package is not accepted by test count alone.

## Method obligations

<a id="N07-M1"></a>
### N07-M1
Write only tests/fixtures and authorized test-owned helpers; mutate only disposable copies or explicit test-owned controls for sensitivity.

<a id="N07-M2"></a>
### N07-M2
Do not force every existing compliant behavior to fail; RED for new missing behavior is a different selected subject policy.

<a id="N07-M3"></a>
### N07-M3
Restore controlled stimuli and bind results to exact test/product revisions; do not weaken an oracle to satisfy tests.

## Four gates

These subject criteria supplement, not replace, the shared Twill gates. A selected segment has a concrete Contract specifying which result obligations it owns. The Goal binding must make segment completion explicit; absent evidence is not an automatic skip.

### Preparation.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N07-PDOR1 | Assigned subject Goal, Scope and the following real input sources are identified: Required properties and target revision; Existing checks, authorized test environment and fixture constraints; Independent expected outcomes and allowed sensitivity controls. | joint | Readable input inventory with revision and authority references; future outputs are not prerequisites. | mechanical facts + assigned Reviewer for meaning |
| N07-PDOR2 | Current Task mechanism, recipient, allowed observations/actions and selected result boundary are known. | joint | Assignment and task-files/backend binding; no new service is required. | existing Task participants |

### Preparation.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N07-PDOD1 | Immediate ExecutionPlan identifies WorkSteps, concrete result, subject inputs, methods and evidence for the selected Goal; SMARFit is grounded without mandatory T. | semantic | Proposed plan, concrete DoR/DoD and Reviewer decision through twill-activity. | Reviewer |
| N07-PDOD2 | The methods needed by the subject obligations are executable with actual capabilities; essential unknowns and permitted outcome qualifications are explicit. | joint | Method/source references and exact effects/limitations; no fictitious commands. | mechanical facts + Reviewer |

### Execution.DoR
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N07-EDOR1 | Accepted Preparation and the frozen current execution Contract are available; the selected input revisions still satisfy the planned prerequisites. | joint | Actual decisions, identities and Admission in the established Task materials. | existing Task mechanism + Reviewer where semantic |
| N07-EDOR2 | Required input access, observation facilities and any explicitly authorized external effects are available now. | joint | Current readback and action prerequisites, not assumed access. | authorized mechanical checker + applicable authority |

### Execution.DoD
| ID | Condition | Method | Evidence | Evaluator |
| --- | --- | --- | --- | --- |
| N07-EDOD1 | Every contracted property is covered by a runnable check or an explicitly authorized exclusion. | joint | ResultRevision, obligation N07-R1, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N07-EDOD2 | Expected outcomes are independent of the implementation under test; fixture identity/setup and restoration are documented. | joint | ResultRevision, obligation N07-R2, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N07-EDOD3 | The package demonstrates detection of plausible wrong behavior under approved controls without changing production behavior. | joint | ResultRevision, obligation N07-R3, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |
| N07-EDOD4 | Runs distinguish passing coverage, observed defects, setup failure and incomplete capture; a test package is not accepted by test count alone. | joint | ResultRevision, obligation N07-R4, actual source/command/observation and attributable semantic conclusion. | Reviewer; mechanical facts can be checked by tools |

## Inspection of the subject Result

Verify actual Goal achievement and evidence applicability, not just fields. Reject unsupported positive claims, omitted mandatory coverage and unauthorized effects. A negative external-subject verdict is distinct from a defective assessment report. Apply only the original accepted obligations in CorrectionReview.

## Result payload

Attach subject artifacts to the existing Twill Result with: identity/input revisions; selected subject goal/segment; outputs and exact locators; method/observations; obligation-to-evidence map; actual semantic decisions; applicability limits; actual effects and unresolved exceptions. These are record conventions, not an API.

## Limits
A standalone suite can correctly pass against the existing product. Accepted coverage cannot be inferred from green results without valid oracles and sensitivity.
