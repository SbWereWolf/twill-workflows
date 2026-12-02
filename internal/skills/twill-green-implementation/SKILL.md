---
name: twill-green-implementation
description: "Implement the accepted SolutionDesign until unchanged agreed requirement checks are GREEN. Produce identified code and goal Evidence within the assigned Activity using twill-activity."
compatibility: "Requires the sibling twill-activity 2.0.0 skill, current assignment and task inputs. Keep the bundle layout or resolve its links explicitly. Does not require a separate Twill service."
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../../language/LANGUAGE-MANIFEST.json"
  version: "1.1.0"
  layer: "subject"
  source-template: "A05"
disable-model-invocation: true
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../../language/README.en.md), [pinned manifest](../../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings, source precedence and required policies; this skill cannot redefine them.

# GREEN implementation

**Skill:** `twill-green-implementation`. **Source clause namespace:** `A05` (traceability labels, not a required route slot or an additional Twill concept).

This skill supplies **what Result each subject WorkStep must produce and how to obtain/verify it**. It does not define how an Activity is processed, assign Roles, open FindingsWindow, approve itself, or select the next Activity. That behavior belongs to [twill-activity](../twill-activity/SKILL.md); the sequence belongs to the calling task-composition skill.

Read the [subject Contract clauses](references/contract.en.md) for applicable inputs, obligations, four gates, output fields and verification before doing subject Work. Bind them through [subject binding](../../references/subject-binding.en.md). During Preparation use its subject preparation requirements to concretize only the imminent execution; during Work use the selected steps below. If assigned Inspection or CorrectionReview, use the same subject criteria only within twill-activity's assigned operation.

A direct invocation can perform this subject Activity when the required inputs and assignment exist; it never silently starts the full code-development route. The ActivityTemplate descriptor is [subject.json](subject.json). Preserve its references in the existing `activity_template_ref` field.

## Goal and subject boundary

**Goal:** Produce the implementation of the accepted new behavior and demonstrate it through unchanged agreed verification and direct Goal observations.

**Included Scope:** Necessary code changes for accepted Requirements, local checks and bounded effect review under the SolutionDesign.

**Excluded:** No weakening checks to get GREEN, new features, broad cleanup, routine full release suite after each edit, or renewed design preference debate.

**Subject Result:** `A05-O1` — GREEN implementation record. All IDs in this document are catalogue-local packaging identifiers, not additional Twill terms.

## Questions that produce subject decisions

These questions are work instruments, not new obligations or a recurring interview. Resolve them from named sources. Ask Customer for an actual clarification or decision only within the assigned authority; do not infer agreement. Reserve CustomerDecision (G53/C20/E21) for keep/replace after repeated ScopeDeviation. Record short factual answers and decisions in the subject output, not private deliberation.

| ID / question | Applicability | Sources | Record the answer as | If unknown or contradicted | Serves |
|---|---|---|---|---|---|
| <a id="A05-Q1"></a>**A05-Q1** — Which accepted design element and Requirement justifies this change? | For each change | the accepted RequirementsBaseline, the accepted SolutionDesign | Change-to-obligation map | Do not make ungrounded changes; defer optional improvement. | A05-R1, A05-M1 |
| <a id="A05-Q2"></a>**A05-Q2** — Does a failing check indicate implementation behavior, environment failure, or a defect in the frozen verification contract? | When diagnosing failures | Actual output, check source and accepted oracle | Diagnosis and applicable next WorkStep | Do not weaken the contract; report a genuine invalid expectation separately. | A05-R2, A05-M2 |
| <a id="A05-Q3"></a>**A05-Q3** — What direct invocation shows that the user Goal is achieved rather than merely satisfying a test count? | Before submission | the accepted RequirementsBaseline examples and actual interface | Goal observation | Report missing or failed observation; do not substitute summary statistics. | A05-R3 |
| <a id="A05-Q4"></a>**A05-Q4** — What existing boundary or behavior does this diff touch? | For current implementation | the current-state dossier constraints and actual diff | Effect/preservation assessment | Qualify unknown effects; no claim of universal absence. | A05-R3, A05-M3 |
| <a id="A05-Q5"></a>**A05-Q5** — Do GREEN output and the check fingerprints refer to the same submitted result? | At final WorkStep | Result revision, the accepted RED verification bundle identities and run context | Coherent implementation Evidence packet | Re-establish affected Evidence; never reuse a stale PASS. | A05-R2, A05-R4 |

## Subject WorkSteps: required results and methods

<a id="A05-W1"></a>

### A05-W1 — Bind implementation inputs

**Entry:** Execution admitted.

**Inputs:** Accepted design, baseline, RED bundle.

**Action:** Read the current target revision, exact check expectations and authorized files/interfaces. Resume confirmed WorkSteps rather than repeat accepted planning.

**Output:** Implementation input record.

**Verification:** V4 identity resolution.

**Step completion:** The intended code and check baseline are unambiguous.

**Continuation:** W2.

**Serves:** A05-R4, A05-M1.

<a id="A05-W2"></a>

### A05-W2 — Implement required behavior

**Entry:** W1 complete.

**Inputs:** Concrete plan, design and requirements.

**Action:** Create the necessary code/state changes, retaining existing interfaces where required. Record which obligation each material change serves.

**Output:** Candidate implementation.

**Verification:** V1 local diff-to-obligation inspection.

**Step completion:** The planned behavior is implemented sufficiently to run its checks.

**Continuation:** W3.

**Serves:** A05-R1, A05-M1.

<a id="A05-W3"></a>

### A05-W3 — Run agreed task checks and diagnose

**Entry:** W2 complete.

**Inputs:** Actual code and frozen verification expectations.

**Action:** Execute the prescribed local commands. Diagnose failures causally and continue authorized implementation Work without changing expectations. Record incomplete/error runs honestly.

**Output:** GREEN evidence or exact failure observations.

**Verification:** V2 outcomes on current source; original oracle comparison.

**Step completion:** All task checks pass or the original criterion is explicitly unfulfilled.

**Continuation:** W2 only for authorized internal implementation correction; W4 on GREEN; no claim of finite internal runtime.

**Serves:** A05-R2, A05-M2, A05-M3.

<a id="A05-W4"></a>

### A05-W4 — Demonstrate the Goal and review effects

**Entry:** W3 GREEN.

**Inputs:** Current implementation, goal examples, AS-IS boundaries.

**Action:** Run direct goal examples. Inspect changed paths for task-boundary effects and preservation. Do not start a full release audit unless contracted.

**Output:** Goal/effect Evidence.

**Verification:** V3 direct output and semantic Scope assessment.

**Step completion:** Goal is observed; known unsupported claims are removed or reported.

**Continuation:** W5.

**Serves:** A05-R3, A05-M3.

<a id="A05-W5"></a>

### A05-W5 — Identify the final implementation

**Entry:** W4 complete.

**Inputs:** Exact submitted revision and check records.

**Action:** Bind implementation, check fingerprints, inputs and results. Refresh only Evidence invalidated by intervening relevant changes.

**Output:** A05-O1 draft.

**Verification:** V2/V4 version consistency.

**Step completion:** No stale success or hidden verification alteration supports submission.

**Continuation:** W6.

**Serves:** A05-R2, A05-R4, A05-M2.

<a id="A05-W6"></a>

### A05-W6 — Identify the complete subject Result

**Entry:** W5 complete.

**Inputs:** A05-O1 and V1–V4.

**Action:** Assemble the implementation revision, unchanged check identities, actual GREEN runs, direct Goal observations and relevant effect assessment into one Result.

**Output:** A05-O1.

**Verification:** All required self-check records present.

**Step completion:** Result is submitted, not self-accepted.

**Continuation:** Subject output assembled. Return to twill-activity for the assigned operation boundary; the calling composition selects subsequent Activities.

**Serves:** A05-R1, A05-R2, A05-R3, A05-R4.
