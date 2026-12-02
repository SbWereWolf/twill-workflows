---
name: twill-adoption
description: "Apply or activate the identified published version and demonstrate its Goal through the actual intended-use entry point. Use for an assigned adoption Activity with twill-activity."
compatibility: "Requires the sibling twill-activity 2.0.0 skill, current assignment and task inputs. Keep the bundle layout or resolve its links explicitly. Does not require a separate Twill service."
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../../language/LANGUAGE-MANIFEST.json"
  version: "1.1.0"
  layer: "subject"
  source-template: "A10"
disable-model-invocation: true
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../../language/README.en.md), [pinned manifest](../../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings, source precedence and required policies; this skill cannot redefine them.

# Adoption into use

**Skill:** `twill-adoption`. **Source clause namespace:** `A10` (traceability labels, not a required route slot or an additional Twill concept).

This skill supplies **what Result each subject WorkStep must produce and how to obtain/verify it**. It does not define how an Activity is processed, assign Roles, open FindingsWindow, approve itself, or select the next Activity. That behavior belongs to [twill-activity](../twill-activity/SKILL.md); the sequence belongs to the calling task-composition skill.

Read the [subject Contract clauses](references/contract.en.md) for applicable inputs, obligations, four gates, output fields and verification before doing subject Work. Bind them through [subject binding](../../references/subject-binding.en.md). During Preparation use its subject preparation requirements to concretize only the imminent execution; during Work use the selected steps below. If assigned Inspection or CorrectionReview, use the same subject criteria only within twill-activity's assigned operation.

A direct invocation can perform this subject Activity when the required inputs and assignment exist; it never silently starts the full code-development route. The ActivityTemplate descriptor is [subject.json](subject.json). Preserve its references in the existing `activity_template_ref` field.

## Goal and subject boundary

**Goal:** Establish that the published version is applied/activated and actually provides the Task Goal through the intended user or operational entry point in the agreed target conditions.

**Included Scope:** Authorized application/activation, observed target identity, intended use and operational handoff of the accepted result.

**Excluded:** No product development, invented production access, publication-as-use claim, guaranteed rollback of arbitrary external effects, or new lifecycle stages after deployment.

**Subject Result:** `A10-O1` — Observed adoption record. All IDs in this document are catalogue-local packaging identifiers, not additional Twill terms.

## Questions that produce subject decisions

These questions are work instruments, not new obligations or a recurring interview. Resolve them from named sources. Ask Customer for an actual clarification or decision only within the assigned authority; do not infer agreement. Reserve CustomerDecision (G53/C20/E21) for keep/replace after repeated ScopeDeviation. Record short factual answers and decisions in the subject output, not private deliberation.

| ID / question | Applicability | Sources | Record the answer as | If unknown or contradicted | Serves |
|---|---|---|---|---|---|
| <a id="A10-Q1"></a>**A10-Q1** — Where and by whom is this release intended to be used, and what authority allows applying it there? | Before effect | Task/Customer decisions and target inventory | Target/use scope and access source | Do not treat access capability as Customer authorization. | A10-R1, A10-M1 |
| <a id="A10-Q2"></a>**A10-Q2** — Could the visible command, route or service still resolve to the previous version? | After application | Actual target entry-point/configuration observations | Entry-point-to-release binding | Observe effective selection, not just install directory contents. | A10-R2, A10-M3 |
| <a id="A10-Q3"></a>**A10-Q3** — What actual interaction demonstrates the original Goal in this target? | Before and after application | the accepted RequirementsBaseline examples, target conditions and accepted documentation | Concrete invocation/outcome and semantic Goal judgment | If only a test/local target is available, label that limit and do not claim intended production use. | A10-R3 |
| <a id="A10-Q4"></a>**A10-Q4** — What effect has already happened if a response was lost? | Only with uncertainty | Target observations and prior operation identity | Partial/completed effect facts | Do not repeat or promise rollback without an authorized method. | A10-M2 |
| <a id="A10-Q5"></a>**A10-Q5** — What should the Customer receive as delivered facts versus deferred opportunities? | Before final handoff | Accepted results, observations and DeferredBacklog | Use record, limits, deferred items for separate decisions | Do not present unobserved Customer acceptance or auto-start deferred Tasks. | A10-R4 |

## Subject WorkSteps: required results and methods

<a id="A10-W1"></a>

### A10-W1 — Inspect target readiness and prior state

**Entry:** Execution admitted.

**Inputs:** Target/use contract, release refs and authority.

**Action:** Observe target/version/entry point and resolve any uncertain prior application. Verify required configuration/input availability.

**Output:** Target-before and release record.

**Verification:** V1 current identities and authority.

**Step completion:** A permitted effect is known or exact missing prerequisite is reported.

**Continuation:** W2 if application needed; W3 if state already established and needs validation.

**Serves:** A10-R1, A10-M1, A10-M2.

<a id="A10-W2"></a>

### A10-W2 — Apply or activate the published version

**Entry:** W1 effect needed.

**Inputs:** Accepted release and actual supported method.

**Action:** Perform the authorized application/activation. Record actual responses and target state; do not develop missing features here.

**Output:** Target-after observation.

**Verification:** V1 observed applied version.

**Step completion:** Application is established or uncertainty is explicitly reported.

**Continuation:** W3 when observable.

**Serves:** A10-R1, A10-M1, A10-M2.

<a id="A10-W3"></a>

### A10-W3 — Resolve the effective consumer entry point

**Entry:** W2 or already-applied state.

**Inputs:** User path/route/service and actual target.

**Action:** Invoke/resolve the intended entry point in its real context. Establish which version is actually used, not merely stored.

**Output:** Entry-point/version Evidence.

**Verification:** V2 actual resolution/version.

**Step completion:** The consumer reaches the intended release.

**Continuation:** W4.

**Serves:** A10-R2, A10-M3.

<a id="A10-W4"></a>

### A10-W4 — Demonstrate the Goal in use

**Entry:** W3 complete.

**Inputs:** Original Goal examples and intended target conditions.

**Action:** Execute or observe the agreed consumer interaction and prescribed target checks. Capture results and evaluate whether the Goal is achieved in that environment.

**Output:** Use and check Evidence.

**Verification:** V3 actual outcome plus semantic assessment.

**Step completion:** Required outcome observed, or original criterion remains unmet.

**Continuation:** W5 on supported outcome.

**Serves:** A10-R3, A10-M3.

<a id="A10-W5"></a>

### A10-W5 — Prepare delivered-state record

**Entry:** W4 complete.

**Inputs:** Target/version/use Evidence and DeferredBacklog.

**Action:** State exactly what is installed/active/used, limitations and delivery facts. Reference deferred opportunities for Customer decisions; do not auto-start them.

**Output:** A10-O1 draft.

**Verification:** V4 attribution and final input consistency.

**Step completion:** The final record distinguishes delivery facts from pending Customer choices.

**Continuation:** W6.

**Serves:** A10-R4, A10-M1.

<a id="A10-W6"></a>

### A10-W6 — Identify the complete subject Result

**Entry:** W5 complete.

**Inputs:** A10-O1 and Evidence.

**Action:** Assemble the identified target state, effective entry point/version, actual Goal observations and remaining limitations. Distinguish observed use from an assumption based only on artifact availability.

**Output:** A10-O1.

**Verification:** V1–V4.

**Step completion:** Target use and original Goal are connected on the recorded release.

**Continuation:** Subject output assembled. Return to twill-activity for the assigned operation boundary; the calling composition selects subsequent Activities.

**Serves:** A10-R1, A10-R2, A10-R3, A10-R4.
