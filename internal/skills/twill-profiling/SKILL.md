---
name: twill-profiling
description: "Produce reproducible measurements and warranted performance/resource conclusions without requiring or performing persistent optimization. Internal subject method; load only through an assigned Task Goal Skill, not as an automatically discovered Task choice."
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

# twill-profiling

This internal Subject Activity Skill defines **what Result to obtain and how**, not another WorkProtocol. Read the selected Goal Skill's binding first. A composition may select a bounded result segment or bind accepted external inputs; it must not fabricate prerequisite Evidence or weaken Twill. Lifecycle and role authority remain in [twill-activity](../twill-activity/SKILL.md). Use the [subject clauses](references/contract.en.md) and [descriptor](subject.json) for the immediate Contract.

## Goal and Result

**Goal:** Produce reproducible measurements and warranted performance/resource conclusions without requiring or performing persistent optimization.

**Result:** Identified raw measurements and/or profiling report with workload, environment, units, uncertainty, observer effects and confirmation results.

**Inputs:** Subject revision, workload and required metrics; Authorized read-only measurement tools and controlled environment; Comparison/uncertainty method and limits defined for this measurement task.

**Boundary:** Baseline, experiment and report can be separate instances selected by a Goal to preserve just-in-time planning and accepted evidence boundaries.

## Questions with outputs

Record the question ID **and text**, concise answer/applicability and source references. These are evidence acquisition aids, not a recurring Customer interview.

| ID / question | Source | Record | Unknown/contradiction |
| --- | --- | --- | --- |
| N08-Q1 — Which workload and metric answer the Goal? | Goal and measurement contract | metric/workload table | Request exact missing workload definition rather than invent it. |
| N08-Q2 — Which factors vary and which must remain comparable? | environment and measurement method | control matrix | Qualify noncomparable observations. |
| N08-Q3 — What do raw values, units and uncertainty actually support? | samples and declared estimator | calculations and limits | No precision claim without method and observations. |
| N08-Q4 — Did confirmation corroborate or refute each claim? | claim IDs and fresh confirmation | reconciliation | Negative confirmation changes conclusions, not raw data. |

## Subject WorkSteps

<a id="N08-W1"></a>
### N08-W1 — Identify measurement conditions

**Entry:** Applicable Execution Admission and accepted subject plan; preceding selected WorkStep complete.

**Inputs:** subject, workload, methods.

**Method:** Record exact versions, machine/runtime conditions, metrics, units and acceptable capture policy.

**Required Result:** measurement specification.

**Verification / Evidence:** All claims have a defined observation basis.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** A missing tool is an unmet prerequisite, not measured zero.

<a id="N08-W2"></a>
### N08-W2 — Capture baseline

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** accepted baseline plan.

**Method:** Run existing observation commands with controlled workload and record all actual repetitions, warm-up and completion.

**Required Result:** baseline samples.

**Verification / Evidence:** Raw data and environment identity match the plan.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Baseline-only binding returns here for Acceptance.

<a id="N08-W3"></a>
### N08-W3 — Perform controlled observations

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** accepted baseline and experimental plan.

**Method:** Change only authorized experimental factors; collect values, repeated measurements, observer effects and interruptions.

**Required Result:** measurement dossier.

**Verification / Evidence:** Comparability/control checks and sample completeness.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Measurement-only binding returns before inference if so selected.

<a id="N08-W4"></a>
### N08-W4 — Analyze values

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** accepted samples and estimator.

**Method:** Compute the declared statistics and supported contrasts; link draft claims to exact data and alternative explanations.

**Required Result:** draft profiling claims.

**Verification / Evidence:** Recompute statistics and examine assumptions.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** No optimization code is produced.

<a id="N08-W5"></a>
### N08-W5 — Confirm and reconcile

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** claim selectors and confirmation methods.

**Method:** Obtain independent/repeated observations and mark confirmed/refuted/unresolved claims; update recommendations and limits consistently.

**Required Result:** confirmation record and final report.

**Verification / Evidence:** No unchanged positive conclusion after contrary evidence.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Uncertainty acceptance follows original DoD.

<a id="N08-W6"></a>
### N08-W6 — Deliver measurement Result

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** raw data, analysis and methods.

**Method:** Package reproducible data/commands, units, scope and final conclusions.

**Required Result:** profiling Result.

**Verification / Evidence:** All declared obligations and claims have traceable observations.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Return; no automatic optimization task.

No assigned Operation is completed merely by describing this algorithm. Produce its real subject output and return it to the existing Twill operation boundary. Do not assign the next Activity or accept your own work.

## Decision closure for every material subject Result

Apply the [shared subject binding](../../references/subject-binding.en.md) and [closed decision policy](../../../language/policies/DECISION-POLICY.en.md). Every selected WorkStep/question yields an actual assessment of the original obligation, identified Evidence or its absence, a closed outcome (DC05 plus the subject-specific class from [coverage](../../../catalogue/decision-coverage.json)), and an Executor-authorized action or recorded blocked dependency. Reviewer must independently evaluate the submitted Result under its assigned Twill Operation; detection and disclosure alone do not satisfy a violated preservation obligation. Do not invent new Workflow branches or subject activity results.
