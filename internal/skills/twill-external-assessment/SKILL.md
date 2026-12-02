---
name: twill-external-assessment
description: "Assess one fixed external Result without repairing it; return a warranted assessment report, not a declaration that the assessed object is ready. Internal subject method; load only through an assigned Task Goal Skill, not as an automatically discovered Task choice."
compatibility: "Uses internal twill-activity 2.0.0, actual Task assignments and accessible subject inputs. Task files and addressed notifications are sufficient for independently managed work."
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../../language/LANGUAGE-MANIFEST.json"
  version: "1.2.0"
  layer: "subject"
disable-model-invocation: true
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../../language/README.en.md), [pinned manifest](../../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings, source precedence and required policies; this skill cannot redefine them.

# twill-external-assessment

This internal Subject Activity Skill defines **what Result to obtain and how**, not another WorkProtocol. Read the selected Goal Skill's binding first. A composition may select a bounded result segment or bind accepted external inputs; it must not fabricate prerequisite Evidence or weaken Twill. Lifecycle and role authority remain in [twill-activity](../twill-activity/SKILL.md). Use the [subject clauses](references/contract.en.md) and [descriptor](subject.json) for the immediate Contract.

## Goal and Result

**Goal:** Assess one fixed external Result without repairing it; return a warranted assessment report, not a declaration that the assessed object is ready.

**Result:** External assessment report containing criterion verdicts or reproducible subject defects, scope coverage, independence facts and evidence.

**Inputs:** Fixed external ResultRevision and boundaries/diff; Conformance criteria or bounded defect-discovery programme selected by the Task Goal; Permitted read-only checks, independence requirements and evidence completeness rules.

**Boundary:** Conclusive negative product findings can be a successful Task result. Missing mandatory checks are not automatically a valid inconclusive result.

## Questions with outputs

Record the question ID **and text**, concise answer/applicability and source references. These are evidence acquisition aids, not a recurring Customer interview.

| ID / question | Source | Record | Unknown/contradiction |
| --- | --- | --- | --- |
| N03-Q1 — Is this conformance verification or defect discovery? | selected goal binding | mode and scope | No assumed mode or unrequested second audit. |
| N03-Q2 — What exact revision and independence are required? | object identity and actor history | subject/assessor record | Do not inspect a moving different object as if unchanged. |
| N03-Q3 — What supports each verdict or defect? | read-only checks and locators | criterion/defect evidence | Unsupported suspicion is a qualified risk, not a proven defect. |
| N03-Q4 — Is missing coverage permitted as a final limitation? | original DoD | completion assessment | Do not manufacture a waiver. |

## Subject WorkSteps

<a id="N03-W1"></a>
### N03-W1 — Fix external subject

**Entry:** Applicable Execution Admission and accepted subject plan; preceding selected WorkStep complete.

**Inputs:** provided revision, assessment purpose.

**Method:** Resolve source identity, diff bounds, author independence and permitted examination. Check that available objects are the assigned ones.

**Required Result:** assessment subject record.

**Verification / Evidence:** Exact revision and authority observation.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Identity failure prevents substantive verdict.

<a id="N03-W2"></a>
### N03-W2 — Instantiate assessment programme

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** criteria/scope and current object.

**Method:** Map each criterion or inspection area to an independent method, evidence and justified exclusions; no remediation plan for the external object.

**Required Result:** criterion/coverage programme.

**Verification / Evidence:** Methods discriminate plausible violations; unresolved criteria remain visible.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Use the accepted programme for W3.

<a id="N03-W3"></a>
### N03-W3 — Perform observations

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** read-only methods and fixed subject.

**Method:** Execute the allowed tests/inspection; save complete outcomes including negative and inconclusive results with exact source locators.

**Required Result:** raw observation set.

**Verification / Evidence:** Observe exit/output/coverage, not just a runner success.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** All outcomes proceed to report synthesis, not product repair.

<a id="N03-W4"></a>
### N03-W4 — Classify subject outcomes

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** observations and original programme.

**Method:** Assign per-criterion statuses or reproduce each defect; describe impact, source location and reproduction. Record no-finding only within examined scope.

**Required Result:** subject verdict and payload defects.

**Verification / Evidence:** Each conclusion follows its actual observation; authorized waivers require owner evidence.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Unknowns cannot satisfy required complete capture.

<a id="N03-W5"></a>
### N03-W5 — Package assessment

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** verdict, coverage, limitations.

**Method:** Produce the report and independence declaration; map unresolved items and exclusions. Twill Reviewer will inspect this report, not correct the external product.

**Required Result:** identified assessment report.

**Verification / Evidence:** Report accuracy, Goal contribution and mandatory evidence completeness.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Return Result; no auto-repair.

No assigned Operation is completed merely by describing this algorithm. Produce its real subject output and return it to the existing Twill operation boundary. Do not assign the next Activity or accept your own work.

## Decision closure for every material subject Result

Apply the [shared subject binding](../../references/subject-binding.en.md) and [closed decision policy](../../../language/policies/DECISION-POLICY.en.md). Every selected WorkStep/question yields an actual assessment of the original obligation, identified Evidence or its absence, a closed outcome (DC05 plus the subject-specific class from [coverage](../../../catalogue/decision-coverage.json)), and an Executor-authorized action or recorded blocked dependency. Reviewer must independently evaluate the submitted Result under its assigned Twill Operation; detection and disclosure alone do not satisfy a violated preservation obligation. Do not invent new Workflow branches or subject activity results.
