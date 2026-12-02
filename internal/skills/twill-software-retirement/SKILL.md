---
name: twill-software-retirement
description: "End authorized use of identified software while satisfying contracted dependency, data, access and residual-service obligations. Internal subject method; load only through an assigned Task Goal Skill, not as an automatically discovered Task choice."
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

# twill-software-retirement

This internal Subject Activity Skill defines **what Result to obtain and how**, not another WorkProtocol. Read the selected Goal Skill's binding first. A composition may select a bounded result segment or bind accepted external inputs; it must not fabricate prerequisite Evidence or weaken Twill. Lifecycle and role authority remain in [twill-activity](../twill-activity/SKILL.md). Use the [subject clauses](references/contract.en.md) and [descriptor](subject.json) for the immediate Contract.

## Goal and Result

**Goal:** End authorized use of identified software while satisfying contracted dependency, data, access and residual-service obligations.

**Result:** Retirement record: affected consumers, handled data/dependencies, stopped/revoked entry points and verified remaining obligations.

**Inputs:** Specific component/version/service to retire and cessation Goal; Consumer/dependency inventory, data and access obligations; Actual authority for disabling access, stopping resources and any data disposition.

**Boundary:** This is an independent Task Goal, not a mandatory final stage of every release. Domain retention and deletion rules come from the assignment, not this skill.

## Questions with outputs

Record the question ID **and text**, concise answer/applicability and source references. These are evidence acquisition aids, not a recurring Customer interview.

| ID / question | Source | Record | Unknown/contradiction |
| --- | --- | --- | --- |
| N12-Q1 — What exactly must cease and what must remain? | Customer goal and inventory | scope/preservation map | No guess that every dependency is expendable. |
| N12-Q2 — Which consumers/data must move or remain accessible? | dependency/data owners and policies | disposition obligations | Unresolved mandatory ownership blocks irreversible action. |
| N12-Q3 — Which effects are reversible and authorized? | runbook/action authority | retirement plan | No generic cleanup permission. |
| N12-Q4 — Which probes prove ceased use and surviving required behavior? | entry points and preservation checks | retirement verification | Process exit alone does not establish completion. |

## Subject WorkSteps

<a id="N12-W1"></a>
### N12-W1 — Map retirement boundary

**Entry:** Applicable Execution Admission and accepted subject plan; preceding selected WorkStep complete.

**Inputs:** target identity, consumers and constraints.

**Method:** Inventory actual entry points, callers, scheduled jobs, data and shared resources; distinguish unknown consumers.

**Required Result:** retirement impact map.

**Verification / Evidence:** Source and observed dependency evidence.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Do not invent a new software-development route.

<a id="N12-W2"></a>
### N12-W2 — Resolve required dispositions

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** data/consumer/access obligations.

**Method:** Specify and verify the contracted transfer/preservation/removal prerequisites and approvals, using existing accepted results where supplied.

**Required Result:** disposition/readiness record.

**Verification / Evidence:** Each mandatory prerequisite has actual evidence.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Missing prerequisites remain unmet, not fictitious migration success.

<a id="N12-W3"></a>
### N12-W3 — Perform authorized cessation

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** accepted exact plan and current state.

**Method:** Disable specified entry points, schedules, credentials and resources through their real owners; capture partial effects.

**Required Result:** cessation/effect record.

**Verification / Evidence:** Actual current identity and permission before each irreversible action.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Uncertain response requires observation, not blind repetition.

<a id="N12-W4"></a>
### N12-W4 — Verify cessation and preservation

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** current target and independent probes.

**Method:** Test that retired entry points are unavailable as intended, consumers have the required alternative, and preserved services/data obligations hold.

**Required Result:** retirement and preservation evidence.

**Verification / Evidence:** Negative access plus positive preserved behavior checked.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Unexpected outage is a failed criterion, not successful retirement.

<a id="N12-W5"></a>
### N12-W5 — Handoff remaining obligations

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** effects, dispositions and verification.

**Method:** Record retired assets, remaining retention/ownership duties and actual notifications; identify any unresolved dependency.

**Required Result:** retirement Result.

**Verification / Evidence:** Goal and every required disposition are supported on actual state.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** No arbitrary extra cleanup after completion.

No assigned Operation is completed merely by describing this algorithm. Produce its real subject output and return it to the existing Twill operation boundary. Do not assign the next Activity or accept your own work.

## Decision closure for every material subject Result

Apply the [shared subject binding](../../references/subject-binding.en.md) and [closed decision policy](../../../language/policies/DECISION-POLICY.en.md). Every selected WorkStep/question yields an actual assessment of the original obligation, identified Evidence or its absence, a closed outcome (DC05 plus the subject-specific class from [coverage](../../../catalogue/decision-coverage.json)), and an Executor-authorized action or recorded blocked dependency. Reviewer must independently evaluate the submitted Result under its assigned Twill Operation; detection and disclosure alone do not satisfy a violated preservation obligation. Do not invent new Workflow branches or subject activity results.
