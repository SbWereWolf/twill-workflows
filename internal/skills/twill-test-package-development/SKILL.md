---
name: twill-test-package-development
description: "Produce useful tests and fixtures for specified existing or proposed behavior, with trustworthy oracles and sensitivity evidence; not necessarily RED. Internal subject method; load only through an assigned Task Goal Skill, not as an automatically discovered Task choice."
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

# twill-test-package-development

This internal Subject Activity Skill defines **what Result to obtain and how**, not another WorkProtocol. Read the selected Goal Skill's binding first. A composition may select a bounded result segment or bind accepted external inputs; it must not fabricate prerequisite Evidence or weaken Twill. Lifecycle and role authority remain in [twill-activity](../twill-activity/SKILL.md). Use the [subject clauses](references/contract.en.md) and [descriptor](subject.json) for the immediate Contract.

## Goal and Result

**Goal:** Produce useful tests and fixtures for specified existing or proposed behavior, with trustworthy oracles and sensitivity evidence; not necessarily RED.

**Result:** Executable test package, coverage map, fixture plan, run evidence and sensitivity controls on identified revisions.

**Inputs:** Required properties and target revision; Existing checks, authorized test environment and fixture constraints; Independent expected outcomes and allowed sensitivity controls.

**Boundary:** A standalone suite can correctly pass against the existing product. Accepted coverage cannot be inferred from green results without valid oracles and sensitivity.

## Questions with outputs

Record the question ID **and text**, concise answer/applicability and source references. These are evidence acquisition aids, not a recurring Customer interview.

| ID / question | Source | Record | Unknown/contradiction |
| --- | --- | --- | --- |
| N07-Q1 — Which contracted property lacks valid proof? | requirements and current tests | coverage gaps | Do not duplicate equivalent accepted proof without cause. |
| N07-Q2 — Where does each expected result come from? | specification, examples, independent computation | oracle sources | Do not call tested production logic for expectations. |
| N07-Q3 — Which realistic wrong implementation would the test detect? | risk/behavior examples | sensitivity plan | A check with no discriminating condition needs design work. |
| N07-Q4 — Were controlled stimuli restored and errors classified? | actual run logs and test environment | sensitivity/run report | Unavailable capture is not positive sensitivity. |

## Subject WorkSteps

<a id="N07-W1"></a>
### N07-W1 — Map coverage and baseline

**Entry:** Applicable Execution Admission and accepted subject plan; preceding selected WorkStep complete.

**Inputs:** properties, target identity and existing tests.

**Method:** Read relevant behavior and existing proof; distinguish new test needs from already adequate coverage.

**Required Result:** coverage/baseline table.

**Verification / Evidence:** Each property has proof or an identified gap.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** No production modification.

<a id="N07-W2"></a>
### N07-W2 — Design oracles and fixtures

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** coverage gaps and environment.

**Method:** Define independent predicates, fixture setup, positive/negative controls and restoration; resolve real commands when files exist.

**Required Result:** test-package design.

**Verification / Evidence:** Walk plausible correct and wrong outputs against each oracle.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Only accepted design goes to implementation.

<a id="N07-W3"></a>
### N07-W3 — Build the package

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** test design and permitted paths.

**Method:** Implement tests/fixtures with independent expectations and registered runnable methods; no production fix.

**Required Result:** test and fixture revision.

**Verification / Evidence:** Static/loader checks and exact method identities.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Proceed with actual runnable checks.

<a id="N07-W4"></a>
### N07-W4 — Execute and classify

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** test package and baseline.

**Method:** Run checks, retain complete output and classify subject failures separately from environment/test failures.

**Required Result:** test run evidence.

**Verification / Evidence:** Actual exit, coverage and revision are recorded.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Negative product result need not invalidate a correct test.

<a id="N07-W5"></a>
### N07-W5 — Prove sensitivity

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** approved disposable controls.

**Method:** Inject the specific wrong behavior in test-owned copies/stimuli; verify the intended check detects it and verify restoration.

**Required Result:** sensitivity and restoration evidence.

**Verification / Evidence:** Detection is for the intended predicate, not an incidental crash.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Failure remains a package defect; no unrelated product repair.

<a id="N07-W6"></a>
### N07-W6 — Deliver package

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** tests, coverage and runs.

**Method:** Assemble commands, fixtures, coverage, oracles, controls and known limits for reuse.

**Required Result:** test-package Result.

**Verification / Evidence:** Reviewer can reproduce normal and sensitivity checks.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Return to Twill.

No assigned Operation is completed merely by describing this algorithm. Produce its real subject output and return it to the existing Twill operation boundary. Do not assign the next Activity or accept your own work.

## Decision closure for every material subject Result

Apply the [shared subject binding](../../references/subject-binding.en.md) and [closed decision policy](../../../language/policies/DECISION-POLICY.en.md). Every selected WorkStep/question yields an actual assessment of the original obligation, identified Evidence or its absence, a closed outcome (DC05 plus the subject-specific class from [coverage](../../../catalogue/decision-coverage.json)), and an Executor-authorized action or recorded blocked dependency. Reviewer must independently evaluate the submitted Result under its assigned Twill Operation; detection and disclosure alone do not satisfy a violated preservation obligation. Do not invent new Workflow branches or subject activity results.
