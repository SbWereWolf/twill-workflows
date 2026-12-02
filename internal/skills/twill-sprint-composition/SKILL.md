---
name: twill-sprint-composition
description: "Produce a coherent set of focused Task Contracts and same-Sprint dependencies that cover the assigned Goal; publish them only under the selected authorized Goal. Internal subject method; load only through an assigned Task Goal Skill, not as an automatically discovered Task choice."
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

# twill-sprint-composition

This internal Subject Activity Skill defines **what Result to obtain and how**, not another WorkProtocol. Read the selected Goal Skill's binding first. A composition may select a bounded result segment or bind accepted external inputs; it must not fabricate prerequisite Evidence or weaken Twill. Lifecycle and role authority remain in [twill-activity](../twill-activity/SKILL.md). Use the [subject clauses](references/contract.en.md) and [descriptor](subject.json) for the immediate Contract.

## Goal and Result

**Goal:** Produce a coherent set of focused Task Contracts and same-Sprint dependencies that cover the assigned Goal; publish them only under the selected authorized Goal.

**Result:** Sprint specification with child contracts, coverage and acyclic dependency graph; publication mode adds actual Sprint/child identity mapping and readback.

**Inputs:** Initial assignment, Customer clarification and accepted constraints; Task goal catalogue and project conventions; Publication schema/owner/authority when actual Sprint creation is required.

**Boundary:** One Task is not automatically a Sprint. A Sprint specification may be final when that was the requested Goal; native Poise sprint_planning completion requires actual publication/readback.

## Questions with outputs

Record the question ID **and text**, concise answer/applicability and source references. These are evidence acquisition aids, not a recurring Customer interview.

| ID / question | Source | Record | Unknown/contradiction |
| --- | --- | --- | --- |
| N06-Q1 — What final Sprint outcome and boundaries are agreed? | assignment and decisions | Goal/coverage target | No invented business priority. |
| N06-Q2 — Does every proposed Task have one distinct result? | decomposition and contracts | child list with source links | Merge duplicates or report gaps in the unaccepted draft. |
| N06-Q3 — Which Result creates each dependency? | child inputs/outputs | DAG edge grounds | No edge merely for preferred ordering. |
| N06-Q4 — Which exact objects were created and which remain unresolved? | publication receipts and readback | alias/ID map | No all-or-nothing success from a partial transaction. |

## Subject WorkSteps

<a id="N06-W1"></a>
### N06-W1 — Frame and decompose

**Entry:** Applicable Execution Admission and accepted subject plan; preceding selected WorkStep complete.

**Inputs:** Goal, constraints and sources.

**Method:** Identify cohesive deliverables and assign stable draft aliases; preserve provenance of each required part.

**Required Result:** decomposition map.

**Verification / Evidence:** Every child serves the Goal; optional opportunities remain separate.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Continue with an evidenced decomposition.

<a id="N06-W2"></a>
### N06-W2 — Author child contracts

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** deliverables and selected goal types.

**Method:** For each child define Goal/Scope, requirements, DoR/DoD, evidence, ownership constraints and coarse Activities. Do not author future detailed execution.

**Required Result:** child Task Contracts.

**Verification / Evidence:** Check result cohesion and individual executability.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** No actual child creation yet.

<a id="N06-W3"></a>
### N06-W3 — Construct dependency graph

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** child inputs/outputs.

**Method:** Create only output-to-input edges inside the Sprint. Validate endpoints, duplicate edges, topological ordering and actual shared-artifact responsibilities.

**Required Result:** same-Sprint DAG and shared-context plan.

**Verification / Evidence:** Algorithmic cycle detection plus semantic dependency grounds.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Cycles are specification defects, not accepted scheduling choices.

<a id="N06-W4"></a>
### N06-W4 — Verify total coverage

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** contracts, graph, original Goal.

**Method:** Trace every source obligation to a child result and final acceptance; check missing/duplicated work and schema without changing the draft during its check.

**Required Result:** validated Sprint specification.

**Verification / Evidence:** Coverage and DAG evidence, no invented future hashes.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Author-only binding returns for Acceptance.

<a id="N06-W5"></a>
### N06-W5 — Publish accepted Sprint

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** accepted exact body and actual authority.

**Method:** Use configured creation owner, preserve actual explicit/automatic ID modes, request identities, aliases and membership. Inspect prior/partial effects before retry.

**Required Result:** creation receipts and child allocation map.

**Verification / Evidence:** No unsupported envelope keys or direct database writes.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** No blind duplicate creation on partial failure.

<a id="N06-W6"></a>
### N06-W6 — Read back published graph

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** Sprint/child identities and receipts.

**Method:** Confirm actual stable contracts, membership, rewritten dependencies and state. Preserve later legitimate child changes rather than resetting them.

**Required Result:** published Sprint Result.

**Verification / Evidence:** Compare stable intended fields and actual edges; report pending discrepancies honestly.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Return; do not start child Tasks.

No assigned Operation is completed merely by describing this algorithm. Produce its real subject output and return it to the existing Twill operation boundary. Do not assign the next Activity or accept your own work.

## Decision closure for every material subject Result

Apply the [shared subject binding](../../references/subject-binding.en.md) and [closed decision policy](../../../language/policies/DECISION-POLICY.en.md). Every selected WorkStep/question yields an actual assessment of the original obligation, identified Evidence or its absence, a closed outcome (DC05 plus the subject-specific class from [coverage](../../../catalogue/decision-coverage.json)), and an Executor-authorized action or recorded blocked dependency. Reviewer must independently evaluate the submitted Result under its assigned Twill Operation; detection and disclosure alone do not satisfy a violated preservation obligation. Do not invent new Workflow branches or subject activity results.
