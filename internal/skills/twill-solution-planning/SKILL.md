---
name: twill-solution-planning
description: "Design how the required change will be achieved from the established current state. Produce SolutionDesign with interfaces, mechanisms, effects and verification intentions; use twill-activity for its lifecycle."
compatibility: "Requires the sibling twill-activity 2.0.0 skill, current assignment and task inputs. Keep the bundle layout or resolve its links explicitly. Does not require a separate Twill service."
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../../language/LANGUAGE-MANIFEST.json"
  version: "1.1.0"
  layer: "subject"
  source-template: "A03"
disable-model-invocation: true
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../../language/README.en.md), [pinned manifest](../../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings, source precedence and required policies; this skill cannot redefine them.

# Solution planning

**Skill:** `twill-solution-planning`. **Source clause namespace:** `A03` (traceability labels, not a required route slot or an additional Twill concept).

This skill supplies **what Result each subject WorkStep must produce and how to obtain/verify it**. It does not define how an Activity is processed, assign Roles, open FindingsWindow, approve itself, or select the next Activity. That behavior belongs to [twill-activity](../twill-activity/SKILL.md); the sequence belongs to the calling task-composition skill.

Read the [subject Contract clauses](references/contract.en.md) for applicable inputs, obligations, four gates, output fields and verification before doing subject Work. Bind them through [subject binding](../../references/subject-binding.en.md). During Preparation use its subject preparation requirements to concretize only the imminent execution; during Work use the selected steps below. If assigned Inspection or CorrectionReview, use the same subject criteria only within twill-activity's assigned operation.

A direct invocation can perform this subject Activity when the required inputs and assignment exist; it never silently starts the full code-development route. The ActivityTemplate descriptor is [subject.json](subject.json). Preserve its references in the existing `activity_template_ref` field.

## Goal and subject boundary

**Goal:** Produce a concrete engineering SolutionDesign that achieves TO-BE from the relevant AS-IS without unrequested behavior.

**Included Scope:** Necessary decisions about interfaces, responsibility, state/data, algorithms, changes and verification seams. Design the solution, not a second general workflow.

**Excluded:** No implementation, testing-framework replacement without need, broad architecture cleanup or detailed execution planning for all future Activities.

**Subject Result:** `A03-O1` — Engineering SolutionDesign. All IDs in this document are catalogue-local packaging identifiers, not additional Twill terms.

## Questions that produce subject decisions

These questions are work instruments, not new obligations or a recurring interview. Resolve them from named sources. Ask Customer for an actual clarification or decision only within the assigned authority; do not infer agreement. Reserve CustomerDecision (G53/C20/E21) for keep/replace after repeated ScopeDeviation. Record short factual answers and decisions in the subject output, not private deliberation.

| ID / question | Applicability | Sources | Record the answer as | If unknown or contradicted | Serves |
|---|---|---|---|---|---|
| <a id="A03-Q1"></a>**A03-Q1** — What part of the design realizes each required observable property? | For every Requirement | the accepted RequirementsBaseline, the current-state dossier | Requirement-to-design map | Identify the unresolved decision; do not claim completeness. | A03-R1 |
| <a id="A03-Q2"></a>**A03-Q2** — Where does input enter, how does state change, and what output or error is observable? | For affected paths | Existing interfaces/data and accepted Goal examples | Interface, data and algorithm decisions | Do not invent a surrounding platform; record missing boundary evidence. | A03-R2 |
| <a id="A03-Q3"></a>**A03-Q3** — What existing behavior or resource could the change affect? | For each touched boundary | AS-IS preservation and dependency map | Necessary impact/preservation decisions | Disclose the unknown effect; avoid absolute no-side-effect claims. | A03-R3 |
| <a id="A03-Q4"></a>**A03-Q4** — How can a check distinguish the intended solution behavior from a plausible wrong one? | For each behavior to verify | Requirements, examples and designed seams | Verification intentions and oracle sources | State absent oracle information before RED starts. | A03-R4 |
| <a id="A03-Q5"></a>**A03-Q5** — Is a proposed choice necessary, or merely a preference for a different design? | When comparing alternatives or reviewing | Contract and applicable rules | Minimal justified decision or DeferredProposal | Do not block the design for discretionary elegance. | A03-M1, A03-M2, A03-R3 |

## Subject WorkSteps: required results and methods

<a id="A03-W1"></a>

### A03-W1 — Map gaps to design responsibilities

**Entry:** Execution admitted.

**Inputs:** the accepted RequirementsBaseline and the current-state dossier.

**Action:** For each new Requirement identify the existing seam and the responsibility needed to close the gap.

**Output:** Responsibility/Requirement map.

**Verification:** Coverage and source refs.

**Step completion:** Every required gap has an owner in the proposed design.

**Continuation:** W2.

**Serves:** A03-R1, A03-M1.

<a id="A03-W2"></a>

### A03-W2 — Specify the observable contract

**Entry:** W1 complete.

**Inputs:** Goal examples, input/output boundaries.

**Action:** Define interfaces, valid/invalid input behavior, data/state transitions and errors needed by the requirement. Preserve unconstrained choices as choices.

**Output:** Interface and behavior specification.

**Verification:** Walk representative and boundary cases against requirements.

**Step completion:** The proposed interface does not alter the agreed obligation.

**Continuation:** W3.

**Serves:** A03-R1, A03-R2, A03-M2.

<a id="A03-W3"></a>

### A03-W3 — Specify engineering mechanisms

**Entry:** W2 complete.

**Inputs:** AS-IS architecture and designed contracts.

**Action:** Describe necessary algorithms, component changes and dependencies at executable design detail. Reuse actual facilities where appropriate; do not code the feature here.

**Output:** SolutionDesign mechanisms.

**Verification:** Check feasible means and applicable rules.

**Step completion:** Required behavior has a plausible implementable mechanism with qualified unknowns.

**Continuation:** W4.

**Serves:** A03-R2, A03-R4, A03-M3.

<a id="A03-W4"></a>

### A03-W4 — Bound effects and preserve compatibility

**Entry:** W3 complete.

**Inputs:** Affected objects and AS-IS constraints.

**Action:** Trace consequences through touched interfaces; identify necessary preservation checks and avoid unrelated cleanup.

**Output:** Impact/preservation map.

**Verification:** Compare design diff in responsibility to Scope.

**Step completion:** Every planned effect is justified or deferred.

**Continuation:** W5.

**Serves:** A03-R3, A03-M1, A03-M2.

<a id="A03-W5"></a>

### A03-W5 — Make verification derivable

**Entry:** W4 complete.

**Inputs:** Design and requirements.

**Action:** Specify observation points, expected outcomes and error cases so verification-development work can create real tests. Leave actual commands to their producer when absent.

**Output:** Requirement-to-verification intentions.

**Verification:** V1/V4 semantic walkthrough.

**Step completion:** No requirement is supported only by testing the implementation against itself.

**Continuation:** W6.

**Serves:** A03-R1, A03-R4, A03-M3.

<a id="A03-W6"></a>

### A03-W6 — Identify the complete subject Result

**Entry:** W5 complete.

**Inputs:** All decisions and mappings.

**Action:** Assemble and identify the SolutionDesign, its Requirement mappings, verification intentions, feasibility grounds and explicit limits.

**Output:** A03-O1.

**Verification:** V1–V4.

**Step completion:** Design and current input identities are in the submitted Result.

**Continuation:** Subject output assembled. Return to twill-activity for the assigned operation boundary; the calling composition selects subsequent Activities.

**Serves:** A03-R1, A03-R2, A03-R3, A03-R4.
