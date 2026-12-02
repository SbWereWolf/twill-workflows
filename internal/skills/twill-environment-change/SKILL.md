---
name: twill-environment-change
description: "Apply only authorized environment/tool configuration changes and prove the required state, without treating rollback or a recorded action as success. Internal subject method; load only through an assigned Task Goal Skill, not as an automatically discovered Task choice."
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

# twill-environment-change

This internal Subject Activity Skill defines **what Result to obtain and how**, not another WorkProtocol. Read the selected Goal Skill's binding first. A composition may select a bounded result segment or bind accepted external inputs; it must not fabricate prerequisite Evidence or weaken Twill. Lifecycle and role authority remain in [twill-activity](../twill-activity/SKILL.md). Use the [subject clauses](references/contract.en.md) and [descriptor](subject.json) for the immediate Contract.

## Goal and Result

**Goal:** Apply only authorized environment/tool configuration changes and prove the required state, without treating rollback or a recorded action as success.

**Result:** Observed before/after environment state, exact changes, effect receipts and current desired-state/no-regression evidence.

**Inputs:** Explicit desired-state predicates and preservation constraints; Identified authorized target, current state and applicable action owner; Actual application/check/recovery methods and permissions.

**Boundary:** Changing an environment is not the same as deploying a published release, nor as code-level Twill Remediation. Goal compositions select the exact state and ownership.

## Questions with outputs

Record the question ID **and text**, concise answer/applicability and source references. These are evidence acquisition aids, not a recurring Customer interview.

| ID / question | Source | Record | Unknown/contradiction |
| --- | --- | --- | --- |
| N09-Q1 — Which observed state will prove the Goal? | target predicates | desired-state checks | No success from a process exit alone. |
| N09-Q2 — What has already changed and which action is authorized now? | current observations, receipts | effect ledger | Unknown effect needs observation before repeat. |
| N09-Q3 — Which preservation/recovery conditions apply? | Contract and existing runbook | guard/recovery plan | No guessed guaranteed rollback. |
| N09-Q4 — Does restored baseline satisfy the new desired state? | baseline and target predicates | final disposition | Usually not; report unsuccessful change honestly. |

## Subject WorkSteps

<a id="N09-W1"></a>
### N09-W1 — Capture actual baseline

**Entry:** Applicable Execution Admission and accepted subject plan; preceding selected WorkStep complete.

**Inputs:** target references and read-only methods.

**Method:** Identify current config/runtime/data and existing partial actions; capture readiness and preservation facts.

**Required Result:** baseline state dossier.

**Verification / Evidence:** Readback binds observations to actual target.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Baseline-only mode returns for Acceptance.

<a id="N09-W2"></a>
### N09-W2 — Resolve change and recovery actions

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** accepted baseline and exact authorized plan.

**Method:** Resolve actual method, preconditions, replay rules, safe interruption and contracted restoration checks; reject missing authority.

**Required Result:** effect-ready plan references.

**Verification / Evidence:** No fabricated commands or blanket destructive permission.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Apply only if required conditions hold.

<a id="N09-W3"></a>
### N09-W3 — Apply minimal authorized change

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** current state and plan.

**Method:** Check action preconditions again; invoke the real owner and retain complete responses/partial effects.

**Required Result:** actual change records.

**Verification / Evidence:** Target readback, not assertion, establishes effect.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** On uncertainty observe; no blind retry.

<a id="N09-W4"></a>
### N09-W4 — Verify current state

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** effect records and agreed methods.

**Method:** Run desired-state and no-regression observations on the actual target; distinguish predicate failure from capture failure.

**Required Result:** state verification evidence.

**Verification / Evidence:** Current identity and complete results.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Only supported results proceed; recovery follows original authorized triggers.

<a id="N09-W5"></a>
### N09-W5 — Account for failure or restoration

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** failed/uncertain result if any.

**Method:** Execute only permitted recovery when triggered; observe restored or residual state. Never label restored old state as achieved new Goal.

**Required Result:** recovery/disposition record.

**Verification / Evidence:** Actual restoration or explicit unresolved effect.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** No unlimited recovery route is introduced.

<a id="N09-W6"></a>
### N09-W6 — Deliver state proof

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** actual target and evidence.

**Method:** State what is changed, preserved, restored or unresolved; include remaining obligations.

**Required Result:** environment Result.

**Verification / Evidence:** Acceptance depends on original target predicates.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Return to Twill; recommendations do not start new work.

No assigned Operation is completed merely by describing this algorithm. Produce its real subject output and return it to the existing Twill operation boundary. Do not assign the next Activity or accept your own work.

## Decision closure for every material subject Result

Apply the [shared subject binding](../../references/subject-binding.en.md) and [closed decision policy](../../../language/policies/DECISION-POLICY.en.md). Every selected WorkStep/question yields an actual assessment of the original obligation, identified Evidence or its absence, a closed outcome (DC05 plus the subject-specific class from [coverage](../../../catalogue/decision-coverage.json)), and an Executor-authorized action or recorded blocked dependency. Reviewer must independently evaluate the submitted Result under its assigned Twill Operation; detection and disclosure alone do not satisfy a violated preservation obligation. Do not invent new Workflow branches or subject activity results.
