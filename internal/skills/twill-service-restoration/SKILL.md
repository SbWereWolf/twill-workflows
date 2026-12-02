---
name: twill-service-restoration
description: "Restore the contracted user-visible service state after disruption using authorized measures; do not require a completed root-cause investigation before mitigation. Internal subject method; load only through an assigned Task Goal Skill, not as an automatically discovered Task choice."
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

# twill-service-restoration

This internal Subject Activity Skill defines **what Result to obtain and how**, not another WorkProtocol. Read the selected Goal Skill's binding first. A composition may select a bounded result segment or bind accepted external inputs; it must not fabricate prerequisite Evidence or weaken Twill. Lifecycle and role authority remain in [twill-activity](../twill-activity/SKILL.md). Use the [subject clauses](references/contract.en.md) and [descriptor](subject.json) for the immediate Contract.

## Goal and Result

**Goal:** Restore the contracted user-visible service state after disruption using authorized measures; do not require a completed root-cause investigation before mitigation.

**Result:** Restoration record: actual symptom/impact, actions, consumer-level recovery observations, residual risks and operational handoff.

**Inputs:** Incident/service identity and current reported impact; Required restored service predicates and authorized operational scope; Known runbooks, telemetry and action permissions; recovery constraints.

**Boundary:** A failed restoration is not accepted as a successful incident Task merely because analysis was thorough. A cause report belongs to a different Goal.

## Questions with outputs

Record the question ID **and text**, concise answer/applicability and source references. These are evidence acquisition aids, not a recurring Customer interview.

| ID / question | Source | Record | Unknown/contradiction |
| --- | --- | --- | --- |
| N10-Q1 — Who is affected and what observation defines restored service? | incident report and service contract | impact/restoration table | Do not substitute server running for customer recovery. |
| N10-Q2 — Which existing mitigation is authorized and has valid prerequisites? | runbook, current state, authority | selected action | Missing destructive authority is not supplied by urgency. |
| N10-Q3 — What consumer check distinguishes partial from full recovery? | service paths and target predicates | recovery observations | State continuing degradation. |
| N10-Q4 — What remains for later diagnosis or prevention? | incident timeline and residual risks | deferred work | Do not delay a proven restoration to perfect a postmortem. |

## Subject WorkSteps

<a id="N10-W1"></a>
### N10-W1 — Establish impact and target

**Entry:** Applicable Execution Admission and accepted subject plan; preceding selected WorkStep complete.

**Inputs:** incident inputs and telemetry.

**Method:** Confirm service identity, current symptoms, affected use and agreed recovery predicates; separate reports from observations.

**Required Result:** incident baseline.

**Verification / Evidence:** Reproducible service-level observations.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Do not initiate whole-estate audit.

<a id="N10-W2"></a>
### N10-W2 — Select authorized mitigation

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** runbook, state and authority.

**Method:** Choose the smallest supported measure whose prerequisites hold; state its verification and failure handling.

**Required Result:** mitigation decision.

**Verification / Evidence:** Actual permission and expected consumer result.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** No root-cause certainty is required unless Contract says so.

<a id="N10-W3"></a>
### N10-W3 — Apply and observe

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** mitigation method and target.

**Method:** Execute within ownership, capture effects and immediately inspect actual target state. Resolve uncertain response before repeating.

**Required Result:** action/effect timeline.

**Verification / Evidence:** Readback on affected service.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Only prescribed recovery actions are available.

<a id="N10-W4"></a>
### N10-W4 — Verify restoration

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** user-visible predicates and observation method.

**Method:** Probe the real entry path and contracted checks under agreed load/conditions; record duration and limits actually observed.

**Required Result:** restoration evidence.

**Verification / Evidence:** All mandatory recovery predicates satisfied, not just health-process flag.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** If not restored, report exact remaining failure under Twill.

<a id="N10-W5"></a>
### N10-W5 — Handoff operational state

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** recovery observations and incident record.

**Method:** State recovered capabilities, residual risks and deferred cause/prevention work; notify the actual operational recipient.

**Required Result:** restoration Result.

**Verification / Evidence:** Service state and unresolved work are separately classified.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** No automatic permanent-fix task.

No assigned Operation is completed merely by describing this algorithm. Produce its real subject output and return it to the existing Twill operation boundary. Do not assign the next Activity or accept your own work.

## Decision closure for every material subject Result

Apply the [shared subject binding](../../references/subject-binding.en.md) and [closed decision policy](../../../language/policies/DECISION-POLICY.en.md). Every selected WorkStep/question yields an actual assessment of the original obligation, identified Evidence or its absence, a closed outcome (DC05 plus the subject-specific class from [coverage](../../../catalogue/decision-coverage.json)), and an Executor-authorized action or recorded blocked dependency. Reviewer must independently evaluate the submitted Result under its assigned Twill Operation; detection and disclosure alone do not satisfy a violated preservation obligation. Do not invent new Workflow branches or subject activity results.
