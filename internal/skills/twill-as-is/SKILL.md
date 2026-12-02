---
name: twill-as-is
description: "Investigate existing code, conditions and processes against accepted TO-BE for an assigned AS-IS Activity. Produce a source-grounded current-state dossier using twill-activity."
compatibility: "Requires the sibling twill-activity 2.0.0 skill, current assignment and task inputs. Keep the bundle layout or resolve its links explicitly. Does not require a separate Twill service."
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../../language/LANGUAGE-MANIFEST.json"
  version: "1.1.0"
  layer: "subject"
  source-template: "A02"
disable-model-invocation: true
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../../language/README.en.md), [pinned manifest](../../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings, source precedence and required policies; this skill cannot redefine them.

# Current-state analysis

**Skill:** `twill-as-is`. **Source clause namespace:** `A02` (traceability labels, not a required route slot or an additional Twill concept).

This skill supplies **what Result each subject WorkStep must produce and how to obtain/verify it**. It does not define how an Activity is processed, assign Roles, open FindingsWindow, approve itself, or select the next Activity. That behavior belongs to [twill-activity](../twill-activity/SKILL.md); the sequence belongs to the calling task-composition skill.

Read the [subject Contract clauses](references/contract.en.md) for applicable inputs, obligations, four gates, output fields and verification before doing subject Work. Bind them through [subject binding](../../references/subject-binding.en.md). During Preparation use its subject preparation requirements to concretize only the imminent execution; during Work use the selected steps below. If assigned Inspection or CorrectionReview, use the same subject criteria only within twill-activity's assigned operation.

A direct invocation can perform this subject Activity when the required inputs and assignment exist; it never silently starts the full code-development route. The ActivityTemplate descriptor is [subject.json](subject.json). Preserve its references in the existing `activity_template_ref` field.

## Goal and subject boundary

**Goal:** Establish the relevant starting state, preserved behavior and implementation gap relative to accepted TO-BE.

**Included Scope:** Source, runtime and interface observations needed to decide how the required change can be made. State limits of the inspected area.

**Excluded:** No whole-estate audit, desired-state redesign, feature implementation or conversion of legacy behavior into new RED obligations.

**Subject Result:** `A02-O1` — Current-state dossier. All IDs in this document are catalogue-local packaging identifiers, not additional Twill terms.

## Questions that produce subject decisions

These questions are work instruments, not new obligations or a recurring interview. Resolve them from named sources. Ask Customer for an actual clarification or decision only within the assigned authority; do not infer agreement. Reserve CustomerDecision (G53/C20/E21) for keep/replace after repeated ScopeDeviation. Record short factual answers and decisions in the subject output, not private deliberation.

| ID / question | Applicability | Sources | Record the answer as | If unknown or contradicted | Serves |
|---|---|---|---|---|---|
| <a id="A02-Q1"></a>**A02-Q1** — Which source boundary or observation can establish the fact needed for each Requirement? | For each investigative question | the accepted RequirementsBaseline requirements and project entry points | Observation-to-Requirement map | Record missing source/access; do not expand to the whole estate. | A02-R1, A02-M1 |
| <a id="A02-Q2"></a>**A02-Q2** — What exact product revision and environment do these observations describe? | Before recording a behavioral conclusion | Repository identity, config and runtime observations | Baseline and Evidence context | Qualify the observation; do not attribute it to another revision. | A02-R2, A02-M2 |
| <a id="A02-Q3"></a>**A02-Q3** — Which existing behavior must remain unchanged and why? | At touched interfaces | Prior constraints, actual characterization | Preservation constraints outside new RED set | Distinguish unknown behavior from a requirement to invent it. | A02-R2, A02-M3 |
| <a id="A02-Q4"></a>**A02-Q4** — Does AS-IS confirm or contradict a material TO-BE premise? | For each relevant condition | Original GoalCondition and observation | Condition status with impact on feasibility | Expose invalid premise without editing TO-BE. | A02-R3, A02-M1 |
| <a id="A02-Q5"></a>**A02-Q5** — What fact is still missing for a solution decision, and is it essential? | Before submission | Gap map and planned solution-design work decisions | Bounded unknowns and consequences | Do not claim readiness for solution-design work where its essential input is unresolved. | A02-R4 |

## Subject WorkSteps: required results and methods

<a id="A02-W1"></a>

### A02-W1 — Bound the investigation

**Entry:** Execution admitted.

**Inputs:** the accepted RequirementsBaseline and observation plan.

**Action:** Select only Requirement-linked boundaries and conditions. List sources to read and observations to execute.

**Output:** Bounded investigation map.

**Verification:** Each observation has an obligation reference.

**Step completion:** No unrelated estate-wide investigation is included.

**Continuation:** W2.

**Serves:** A02-R1, A02-M1.

<a id="A02-W2"></a>

### A02-W2 — Identify the baseline

**Entry:** W1 complete.

**Inputs:** Authorized target and repository/runtime identity.

**Action:** Record source/config/environment identity and initial Task baseline. Record existing uncommitted changes as inputs, not your work.

**Output:** Baseline identity record.

**Verification:** Readback or checksums; source/runtime scope distinguished.

**Step completion:** Evidence can be attributed to the observed state.

**Continuation:** W3.

**Serves:** A02-R2, A02-M2.

<a id="A02-W3"></a>

### A02-W3 — Observe relevant current behavior

**Entry:** W2 complete.

**Inputs:** Source and diagnostic procedures.

**Action:** Read the relevant implementation and run approved characterization. Capture actual outputs and non-executed limitations; do not alter the product.

**Output:** Fact and compatibility records.

**Verification:** V1/V2 source locations and observations.

**Step completion:** Each claim has an actual source and stated coverage.

**Continuation:** W4.

**Serves:** A02-R1, A02-R2, A02-M2, A02-M3.

<a id="A02-W4"></a>

### A02-W4 — Compare required and actual state

**Entry:** W3 complete.

**Inputs:** Requirements, GoalConditions and facts.

**Action:** Classify each gap, existing fulfillment and contradicted premise. Keep preservation constraints separate from new changes.

**Output:** Gap/condition map.

**Verification:** Compare against unmodified the accepted RequirementsBaseline.

**Step completion:** No contradiction is hidden or resolved by revising requirements.

**Continuation:** W5; material contradiction prevents positive applicable gate.

**Serves:** A02-R3, A02-M1, A02-M3.

<a id="A02-W5"></a>

### A02-W5 — Assess readiness for design

**Entry:** W4 complete.

**Inputs:** Gap map and relevant unknowns.

**Action:** Identify decisions solution-design work can support from facts; report essential unknowns and exact missing evidence rather than speculative solutions.

**Output:** Bounded sufficiency/limits statement.

**Verification:** V4 semantic assessment.

**Step completion:** The design-relevant unknowns are disclosed and classified.

**Continuation:** W6.

**Serves:** A02-R4, A02-M2.

<a id="A02-W6"></a>

### A02-W6 — Identify the complete subject Result

**Entry:** W5 complete.

**Inputs:** Facts, baseline, mappings.

**Action:** Assemble and identify the current-state dossier with source-linked Evidence, confirmed facts and unresolved limits; keep the accepted TO-BE unchanged.

**Output:** A02-O1.

**Verification:** V1–V4.

**Step completion:** The exact dossier and upstream identities are recorded.

**Continuation:** Subject output assembled. Return to twill-activity for the assigned operation boundary; the calling composition selects subsequent Activities.

**Serves:** A02-R1, A02-R2, A02-R3, A02-R4, A02-M1.
