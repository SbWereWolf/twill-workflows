---
name: twill-failure-diagnostics
description: "Establish an evidence-supported cause of a bounded failure, or an explicitly permitted unresolved diagnosis, without performing permanent repairs. Internal subject method; load only through an assigned Task Goal Skill, not as an automatically discovered Task choice."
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

# twill-failure-diagnostics

This internal Subject Activity Skill defines **what Result to obtain and how**, not another WorkProtocol. Read the selected Goal Skill's binding first. A composition may select a bounded result segment or bind accepted external inputs; it must not fabricate prerequisite Evidence or weaken Twill. Lifecycle and role authority remain in [twill-activity](../twill-activity/SKILL.md). Use the [subject clauses](references/contract.en.md) and [descriptor](subject.json) for the immediate Contract.

## Goal and Result

**Goal:** Establish an evidence-supported cause of a bounded failure, or an explicitly permitted unresolved diagnosis, without performing permanent repairs.

**Result:** Reproduction and experiment dossier and/or causal report with confirmed/refuted hypotheses, limitations and recommendations.

**Inputs:** Reported symptoms with time/environment identity; Read-only access to relevant logs/config/source; authorized safe reproducer; Agreed diagnostic boundaries, causal predicates and policy for unresolved outcomes.

**Boundary:** An incident-restoration Task is a different Goal. Diagnostic reproductions are not permission to leave the service changed.

## Questions with outputs

Record the question ID **and text**, concise answer/applicability and source references. These are evidence acquisition aids, not a recurring Customer interview.

| ID / question | Source | Record | Unknown/contradiction |
| --- | --- | --- | --- |
| N04-Q1 — What exactly happened and on which version/environment? | reported symptom, logs, identities | symptom table | Separate unverified report from observed fact. |
| N04-Q2 — What observation separates competing causes? | hypotheses, controls | experiment predictions | Record hypotheses that cannot yet be discriminated. |
| N04-Q3 — What could falsify the leading explanation? | causal claim and counterexample methods | confirmation plan/result | Retain unresolved status when evidence is insufficient. |
| N04-Q4 — Did confirmation actually support the cause? | exact confirmation receipts | causal reconciliation | No recommendation execution or invented positive verdict. |

## Subject WorkSteps

<a id="N04-W1"></a>
### N04-W1 — Identify symptoms and target

**Entry:** Applicable Execution Admission and accepted subject plan; preceding selected WorkStep complete.

**Inputs:** symptom report, source/runtime identity.

**Method:** Bound the incident, trace actual logs and qualify source status without deciding its cause.

**Required Result:** intake dossier.

**Verification / Evidence:** Evidence supports the described symptom/time.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Continue within read authority.

<a id="N04-W2"></a>
### N04-W2 — Reproduce or establish non-reproduction

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** accepted reproducer and capture method.

**Method:** Run safe read-only observations or authorized replica; capture environment, inputs, actual symptom and completeness.

**Required Result:** reproduction evidence.

**Verification / Evidence:** Reproduction command and actual result are linked to target identity.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** A reproduction-only binding returns here for Acceptance.

<a id="N04-W3"></a>
### N04-W3 — Execute discriminating experiments

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** accepted reproduction; hypotheses and controls.

**Method:** State competing predictions, vary only authorized test conditions, and collect distinguishable observations. Do not repair the actual target.

**Required Result:** hypothesis/experiment matrix.

**Verification / Evidence:** Each result supports, refutes or fails to distinguish a hypothesis.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Experiment-only binding returns here when its DoD is met.

<a id="N04-W4"></a>
### N04-W4 — Form causal explanation

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** accepted experiment evidence.

**Method:** Relate symptoms to mechanisms and alternatives; state concise inference and exact assumptions.

**Required Result:** draft causal report.

**Verification / Evidence:** Correlation alone is not named a confirmed cause.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** No production changes.

<a id="N04-W5"></a>
### N04-W5 — Confirm and reconcile

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** draft claim IDs and accepted confirmation methods.

**Method:** Attempt the planned falsification or independent repeat; reconcile root-cause status and recommendations to confirmed/refuted/unresolved observations.

**Required Result:** confirmation record and revised report.

**Verification / Evidence:** Every affected claim reflects the result.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Unresolved is acceptable only under original criteria.

<a id="N04-W6"></a>
### N04-W6 — Deliver diagnosis

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** all applicable dossiers and report.

**Method:** State the diagnosis, proof boundary and deferred remediation options; keep proposed fixes separate from performed work.

**Required Result:** diagnosis Result.

**Verification / Evidence:** Coverage, revision links, causal support and exclusions checked.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Return for Twill Inspection.

No assigned Operation is completed merely by describing this algorithm. Produce its real subject output and return it to the existing Twill operation boundary. Do not assign the next Activity or accept your own work.

## Decision closure for every material subject Result

Apply the [shared subject binding](../../references/subject-binding.en.md) and [closed decision policy](../../../language/policies/DECISION-POLICY.en.md). Every selected WorkStep/question yields an actual assessment of the original obligation, identified Evidence or its absence, a closed outcome (DC05 plus the subject-specific class from [coverage](../../../catalogue/decision-coverage.json)), and an Executor-authorized action or recorded blocked dependency. Reviewer must independently evaluate the submitted Result under its assigned Twill Operation; detection and disclosure alone do not satisfy a violated preservation obligation. Do not invent new Workflow branches or subject activity results.
