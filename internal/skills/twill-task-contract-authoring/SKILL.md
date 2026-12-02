---
name: twill-task-contract-authoring
description: "Produce one coherent verifiable Task Contract and, only when the selected Goal requires it, create/read back the corresponding Task through its established owner. Internal subject method; load only through an assigned Task Goal Skill, not as an automatically discovered Task choice."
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

# twill-task-contract-authoring

This internal Subject Activity Skill defines **what Result to obtain and how**, not another WorkProtocol. Read the selected Goal Skill's binding first. A composition may select a bounded result segment or bind accepted external inputs; it must not fabricate prerequisite Evidence or weaken Twill. Lifecycle and role authority remain in [twill-activity](../twill-activity/SKILL.md). Use the [subject clauses](references/contract.en.md) and [descriptor](subject.json) for the immediate Contract.

## Goal and Result

**Goal:** Produce one coherent verifiable Task Contract and, only when the selected Goal requires it, create/read back the corresponding Task through its established owner.

**Result:** One Task specification and optional actual published Task identity/readback; no invented ready/start state.

**Inputs:** Source assignment and Customer statements/clarifications; Available goal catalogue, project constraints and accepted input identities; Existing task mechanism and explicit creation authority when publication is required.

**Boundary:** The Customer may request a draft only, but the Poise task_planning goal requires real publication. The composition selects this before Work; it cannot be downgraded after failure.

## Questions with outputs

Record the question ID **and text**, concise answer/applicability and source references. These are evidence acquisition aids, not a recurring Customer interview.

| ID / question | Source | Record | Unknown/contradiction |
| --- | --- | --- | --- |
| N05-Q1 — What single externally verifiable result is requested? | assignment and Customer decisions | Goal/Scope | Return exact unresolved ambiguity. |
| N05-Q2 — Which requirements and acceptance checks establish it? | source requirements and goal catalogue | requirements/DoD matrix | No unverifiable promise or arbitrary deadline. |
| N05-Q3 — What inputs are genuine prerequisites rather than outputs of this Task? | source dependencies | DoR/dependency list | Detect circular prerequisites. |
| N05-Q4 — Is the request a specification or actual publication? | selected composition and authority | publication disposition | No claim of creation without readback. |

## Subject WorkSteps

<a id="N05-W1"></a>
### N05-W1 — Frame and classify

**Entry:** Applicable Execution Admission and accepted subject plan; preceding selected WorkStep complete.

**Inputs:** assignment, catalogue, decisions.

**Method:** Separate requested result, constraints and exclusions; choose a supported goal classification and preserve exact owner decisions.

**Required Result:** framing/classification record.

**Verification / Evidence:** Goal and classification do not add unrequested work.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Material ambiguity uses Customer clarification.

<a id="N05-W2"></a>
### N05-W2 — Author obligations

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** accepted framing and inputs.

**Method:** Assign requirement IDs, define conditions and outcome checks; map every obligation to the source Goal.

**Required Result:** requirement and acceptance matrix.

**Verification / Evidence:** Necessary and sufficient within stated conditions; no false completeness.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Continue once draft contradictions resolved.

<a id="N05-W3"></a>
### N05-W3 — Define executable contract

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** requirements and actual inputs.

**Method:** Specify DoR, DoD, verification methods, preservation constraints, prerequisites and coarse Activities. Do not detail all future WorkSteps.

**Required Result:** Task Contract draft.

**Verification / Evidence:** Check executability, dependency acyclicity and verification independence.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Draft remains unaccepted.

<a id="N05-W4"></a>
### N05-W4 — Validate the specification

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** draft, actual local schema if present.

**Method:** Read back fields, resolve references, check Goal coverage and schema through available supported validation; separate content errors from unavailable host.

**Required Result:** validated specification Result.

**Verification / Evidence:** No missing mandatory field, unresolved essential decision or placeholder proof.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Author-only binding returns for Acceptance before publication.

<a id="N05-W5"></a>
### N05-W5 — Publish exact accepted intent

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** accepted payload, creation authority, real owner.

**Method:** Check prior receipt by stable request identity; create or update only the authorized object through the supported route, or save in the selected task-files mechanism.

**Required Result:** actual Task identity/creation receipt.

**Verification / Evidence:** No raw DB edits; exact payload and selected ID policy observed.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** On uncertain/partial effect observe before retry, no silent recreation.

<a id="N05-W6"></a>
### N05-W6 — Read back and deliver

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** actual object and receipt.

**Method:** Compare stable contract fields with the accepted payload; report actual state without asserting execution readiness or start.

**Required Result:** published Task record.

**Verification / Evidence:** Readback verifies identity, scope and payload; legitimate later progress is not overwritten.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Return publication Result to Twill.

No assigned Operation is completed merely by describing this algorithm. Produce its real subject output and return it to the existing Twill operation boundary. Do not assign the next Activity or accept your own work.

## Decision closure for every material subject Result

Apply the [shared subject binding](../../references/subject-binding.en.md) and [closed decision policy](../../../language/policies/DECISION-POLICY.en.md). Every selected WorkStep/question yields an actual assessment of the original obligation, identified Evidence or its absence, a closed outcome (DC05 plus the subject-specific class from [coverage](../../../catalogue/decision-coverage.json)), and an Executor-authorized action or recorded blocked dependency. Reviewer must independently evaluate the submitted Result under its assigned Twill Operation; detection and disclosure alone do not satisfy a violated preservation obligation. Do not invent new Workflow branches or subject activity results.
