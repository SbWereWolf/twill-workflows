---
name: twill-to-be
description: "Derive new Requirements, GoalConditions and goal examples from Intent for an assigned TO-BE Activity. Use with twill-activity; provides subject WorkSteps, results and verification, not lifecycle orchestration."
compatibility: "Requires the sibling twill-activity 2.0.0 skill, current assignment and task inputs. Keep the bundle layout or resolve its links explicitly. Does not require a separate Twill service."
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../../language/LANGUAGE-MANIFEST.json"
  version: "1.1.0"
  layer: "subject"
  source-template: "A01"
disable-model-invocation: true
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../../language/README.en.md), [pinned manifest](../../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings, source precedence and required policies; this skill cannot redefine them.

# Intent and requirements analysis

**Skill:** `twill-to-be`. **Source clause namespace:** `A01` (traceability labels, not a required route slot or an additional Twill concept).

This skill supplies **what Result each subject WorkStep must produce and how to obtain/verify it**. It does not define how an Activity is processed, assign Roles, open FindingsWindow, approve itself, or select the next Activity. That behavior belongs to [twill-activity](../twill-activity/SKILL.md); the sequence belongs to the calling task-composition skill.

Read the [subject Contract clauses](references/contract.en.md) for applicable inputs, obligations, four gates, output fields and verification before doing subject Work. Bind them through [subject binding](../../references/subject-binding.en.md). During Preparation use its subject preparation requirements to concretize only the imminent execution; during Work use the selected steps below. If assigned Inspection or CorrectionReview, use the same subject criteria only within twill-activity's assigned operation.

A direct invocation can perform this subject Activity when the required inputs and assignment exist; it never silently starts the full code-development route. The ActivityTemplate descriptor is [subject.json](subject.json). Preserve its references in the existing `activity_template_ref` field.

## Goal and subject boundary

**Goal:** Derive the required new properties of the Result that make the Customer Goal true under explicitly stated GoalConditions.

**Included Scope:** Intent, desired observable outcome, applicable stated conditions, new Requirements, their necessity and collective sufficiency. Establish the requirement baseline; do not investigate the whole existing system.

**Excluded:** No AS-IS audit, implementation choice, RED tests, product changes or detailed plans for later Activities. Do not turn your interpretation into Customer agreement.

**Subject Result:** `A01-O1` — Requirements packet. All IDs in this document are catalogue-local packaging identifiers, not additional Twill terms.

## Questions that produce subject decisions

These questions are work instruments, not new obligations or a recurring interview. Resolve them from named sources. Ask Customer for an actual clarification or decision only within the assigned authority; do not infer agreement. Reserve CustomerDecision (G53/C20/E21) for keep/replace after repeated ScopeDeviation. Record short factual answers and decisions in the subject output, not private deliberation.

| ID / question | Applicability | Sources | Record the answer as | If unknown or contradicted | Serves |
|---|---|---|---|---|---|
| <a id="A01-Q1"></a>**A01-Q1** — What observable change makes the Goal true, and what plausible Result would still fail it? | Always | Intent, Goal, Customer examples | Goal examples and counterexamples in the requirements packet | Record the exact ambiguity; do not infer assent or proceed to a sufficiency claim. | A01-R1, A01-R3 |
| <a id="A01-Q2"></a>**A01-Q2** — Which conditions are stated premises, which are already observed, and which lack a basis? | For each material premise | Source statements and existing authorized observations | GoalCondition status and source | Label unknown; apply the admitted conditional-analysis boundary. | A01-R2, A01-M3 |
| <a id="A01-Q3"></a>**A01-Q3** — Why is each proposed Requirement needed, and what part of the Goal remains uncovered? | For every Requirement and for the set | Goal, conditions, constraints | Necessity and collective-sufficiency mapping | Record missing coverage rather than claiming completion. | A01-R1, A01-R3 |
| <a id="A01-Q4"></a>**A01-Q4** — Is this a required property, a preferred implementation, or preservation of existing behavior? | For each proposed obligation | Task Scope and explicit constraints | Separate requirements, compatibility constraints, DeferredProposal candidates | Do not invent legacy facts; AS-IS will establish them. | A01-R4, A01-M2 |
| <a id="A01-Q5"></a>**A01-Q5** — What smallest examples distinguish fulfillment from merely plausible output? | Before submitting TO-BE | Accepted meaning of Goal and numeric/domain examples if supplied | Positive/negative goal examples with oracle source | Do not fabricate domain values; identify the missing decision. | A01-R3, A01-R4 |

## Subject WorkSteps: required results and methods

<a id="A01-W1"></a>

### A01-W1 — Extract the desired outcome

**Entry:** Execution admitted.

**Inputs:** Intent, Goal, Scope.

**Action:** Read exact statements; write the required externally observable change and excluded outcomes. Separate your interpretation from the quoted source.

**Output:** Goal interpretation with source refs.

**Verification:** Compare interpretation with source and required decision authority.

**Step completion:** The interpretation is supported, or an exact unresolved issue is reported.

**Continuation:** W2 only for a supported or explicitly conditional interpretation.

**Serves:** A01-R1, A01-M1, A01-M3.

<a id="A01-W2"></a>

### A01-W2 — Inventory applicability conditions

**Entry:** W1 complete.

**Inputs:** Stated conditions and existing observations.

**Action:** Assign a source and status to each condition. Identify which premises the sufficiency claim depends on; do not run the later AS-IS programme.

**Output:** GoalCondition table.

**Verification:** Every material assumption has a source/status.

**Step completion:** No hidden premise is used.

**Continuation:** W3.

**Serves:** A01-R2, A01-M1, A01-M3.

<a id="A01-W3"></a>

### A01-W3 — Derive new obligations

**Entry:** W2 complete.

**Inputs:** Goal interpretation and conditions.

**Action:** Express required properties independently of a preferred technique. Assign stable Requirement IDs, expected observations and applicable conditions; separate preservation constraints.

**Output:** Requirement records and compatibility list.

**Verification:** Check IDs and contradictions; apply semantic necessity test.

**Step completion:** Each entry is required within Scope rather than optional improvement.

**Continuation:** W4.

**Serves:** A01-R1, A01-R4, A01-M2.

<a id="A01-W4"></a>

### A01-W4 — Test collective sufficiency

**Entry:** W3 complete.

**Inputs:** Requirements and Goal.

**Action:** Trace each part of the Goal to the set of Requirements. Examine concrete outcomes that satisfy the list but could still miss the Goal; resolve within the unfrozen draft only.

**Output:** Coverage mapping and sufficiency grounds.

**Verification:** Reviewer-readable examples with explicit oracle/premise source.

**Step completion:** No unexplained gap in the stated sufficiency conclusion.

**Continuation:** W5 or report unmet original condition.

**Serves:** A01-R3, A01-M3.

<a id="A01-W5"></a>

### A01-W5 — Write goal examples and packet

**Entry:** W4 complete.

**Inputs:** Derived requirements and mappings.

**Action:** Record distinguishing positive/negative examples; assemble condition and compatibility records with one identity manifest.

**Output:** A01-O1 draft requirements packet.

**Verification:** V1–V4 on this revision.

**Step completion:** All expected fields are populated or explicitly qualified.

**Continuation:** W6.

**Serves:** A01-R1, A01-R2, A01-R3, A01-R4.

<a id="A01-W6"></a>

### A01-W6 — Identify the complete subject Result

**Entry:** W5 complete.

**Inputs:** Packet and admitted criteria.

**Action:** Perform the planned packet self-checks; record the exact packet revision, conditional premises, unresolved limitations and the Evidence needed to request a requirements-baseline decision.

**Output:** Versioned packet plus Evidence.

**Verification:** Mechanical links/IDs and recorded semantic grounds.

**Step completion:** The exact submitted revision and limitations are recorded.

**Continuation:** Subject output assembled. Return to twill-activity for the assigned operation boundary; the calling composition selects subsequent Activities.

**Serves:** A01-R1, A01-R2, A01-R3, A01-R4, A01-M3.
