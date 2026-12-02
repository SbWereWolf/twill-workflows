---
name: twill-documentation
description: "Map Requirements to accurate usage and maintenance documentation and verify documented behavior. Use for an assigned documentation Activity with twill-activity; preserve the Task-wide no-code rule."
compatibility: "Requires the sibling twill-activity 2.0.0 skill, current assignment and task inputs. Keep the bundle layout or resolve its links explicitly. Does not require a separate Twill service."
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../../language/LANGUAGE-MANIFEST.json"
  version: "1.1.0"
  layer: "subject"
  source-template: "A07"
disable-model-invocation: true
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../../language/README.en.md), [pinned manifest](../../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings, source precedence and required policies; this skill cannot redefine them.

# Solution documentation

**Skill:** `twill-documentation`. **Source clause namespace:** `A07` (traceability labels, not a required route slot or an additional Twill concept).

This skill supplies **what Result each subject WorkStep must produce and how to obtain/verify it**. It does not define how an Activity is processed, assign Roles, open FindingsWindow, approve itself, or select the next Activity. That behavior belongs to [twill-activity](../twill-activity/SKILL.md); the sequence belongs to the calling task-composition skill.

Read the [subject Contract clauses](references/contract.en.md) for applicable inputs, obligations, four gates, output fields and verification before doing subject Work. Bind them through [subject binding](../../references/subject-binding.en.md). During Preparation use its subject preparation requirements to concretize only the imminent execution; during Work use the selected steps below. If assigned Inspection or CorrectionReview, use the same subject criteria only within twill-activity's assigned operation.

A direct invocation can perform this subject Activity when the required inputs and assignment exist; it never silently starts the full code-development route. The ActivityTemplate descriptor is [subject.json](subject.json). Preserve its references in the existing `activity_template_ref` field.

## Goal and subject boundary

**Goal:** Make use and maintenance documentation consistent with the new Requirements and actual effective implementation, reusing already accurate text where sufficient.

**Included Scope:** Task-wide code-change applicability, requirement-to-documentation mapping, necessary text updates and verification of documented actions.

**Excluded:** No automatic rewrite of correct text, exhaustive redesign documentation, no-code skip inferred from an unchanged refactoring stage, or new product functions to match invented documentation.

**Subject Result:** `A07-O1` — Documentation and applicability record. All IDs in this document are catalogue-local packaging identifiers, not additional Twill terms.

## Questions that produce subject decisions

These questions are work instruments, not new obligations or a recurring interview. Resolve them from named sources. Ask Customer for an actual clarification or decision only within the assigned authority; do not infer agreement. Reserve CustomerDecision (G53/C20/E21) for keep/replace after repeated ScopeDeviation. Record short factual answers and decisions in the subject output, not private deliberation.

| ID / question | Applicability | Sources | Record the answer as | If unknown or contradicted | Serves |
|---|---|---|---|---|---|
| <a id="A07-Q1"></a>**A07-Q1** — Did this Task change code relative to its starting baseline, even if refactoring was skipped? | Always | the current-state dossier baseline and the effective implementation selection effective source | Applicability record | Do not infer no-change from a missing diff or a previous skip label. | A07-R1, A07-M3 |
| <a id="A07-Q2"></a>**A07-Q2** — Which existing section already describes each Requirement correctly? | Applicable branch | Existing docs and the accepted RequirementsBaseline | Requirement-to-section map with reuse/update decision | Mark genuine missing coverage; do not rewrite unrelated sections. | A07-R2, A07-M1 |
| <a id="A07-Q3"></a>**A07-Q3** — Can a user follow these commands and obtain the stated output from this version? | For documented usage | Effective implementation and planned examples | Observed example evidence | Report unavailable or failed action; do not claim it ran. | A07-R3, A07-M2 |
| <a id="A07-Q4"></a>**A07-Q4** — What maintenance behavior is actually changed and needs explanation? | Within Task Scope | Requirements, design, actual configuration/behavior | Necessary maintenance instructions | Do not turn documentation into a general operations manual. | A07-R3, A07-M1 |
| <a id="A07-Q5"></a>**A07-Q5** — Which source and documentation identities does integration receive? | Both result branches | Effective-source and documentation records | A07 output links and preserved upstream inputs | No missing handoff merely because no text was edited. | A07-R4 |

## Subject WorkSteps: required results and methods

<a id="A07-W1"></a>

### A07-W1 — Establish documentation applicability

**Entry:** Execution admitted.

**Inputs:** the current-state dossier baseline and the effective implementation selection effective source.

**Action:** Compare Task-wide code revisions. Record what is code versus documentation for this Task. A missing comparison is unknown, not no-change.

**Output:** Applicability Evidence.

**Verification:** V1 Task-wide range and classification.

**Step completion:** Branch is grounded in actual code changes.

**Continuation:** W2 if code changed; W5 if explicitly no code change.

**Serves:** A07-R1, A07-M3.

<a id="A07-W2"></a>

### A07-W2 — Map requirements to existing text

**Entry:** Applicable branch.

**Inputs:** the accepted RequirementsBaseline and documentation inventory.

**Action:** Locate sections for each Requirement. Decide reuse versus minimal update and identify missing coverage. Keep result mapping machine-inspectable.

**Output:** Documentation coverage map.

**Verification:** V2 complete Requirement IDs and resolvable section refs.

**Step completion:** Every required property has a planned section.

**Continuation:** W3.

**Serves:** A07-R2, A07-M1.

<a id="A07-W3"></a>

### A07-W3 — Update only necessary documentation

**Entry:** W2 complete.

**Inputs:** Coverage map and effective behavior.

**Action:** Create or edit the required usage/maintenance text; do not change accurate unrelated prose or product behavior.

**Output:** Documentation revision.

**Verification:** Requirement and behavior comparison.

**Step completion:** Necessary coverage exists; reuse remains explicit.

**Continuation:** W4.

**Serves:** A07-R2, A07-R3, A07-M1.

<a id="A07-W4"></a>

### A07-W4 — Verify text and documented actions

**Entry:** W3 complete.

**Inputs:** Text, effective source and agreed examples.

**Action:** Resolve links; compare semantics to requirements and observed tests; run the contracted examples or collect the specified observations.

**Output:** Documentation Evidence.

**Verification:** V2/V3 current revision and actual outcomes.

**Step completion:** Text is supported, or exact original criteria remain unfulfilled.

**Continuation:** W5.

**Serves:** A07-R2, A07-R3, A07-M2.

<a id="A07-W5"></a>

### A07-W5 — Package documentation or reviewed no-change grounds

**Entry:** W1 skip branch or W4 complete.

**Inputs:** Applicability record, effective source, docs if applicable.

**Action:** Select documentation refs and source identity; on no-code branch retain existing docs refs where needed and no-change evidence. Keep branch labels as serialization only.

**Output:** A07-O1 draft.

**Verification:** V1/V4 coherent next inputs.

**Step completion:** Integration has a complete input even with no text changes.

**Continuation:** W6.

**Serves:** A07-R1, A07-R4, A07-M3.

<a id="A07-W6"></a>

### A07-W6 — Identify the complete subject Result

**Entry:** W5 complete.

**Inputs:** A07-O1 and Evidence.

**Action:** Assemble the source/documentation identities, Requirement-to-section mapping, applicability grounds and observations of documented behavior. Record a no-code outcome only on the specified Task-wide basis.

**Output:** A07-O1.

**Verification:** All applicable V1–V4 evidence.

**Step completion:** Disposition and limits are explicit; product modifications are not hidden in docs.

**Continuation:** Subject output assembled. Return to twill-activity for the assigned operation boundary; the calling composition selects subsequent Activities.

**Serves:** A07-R1, A07-R2, A07-R3, A07-R4.
