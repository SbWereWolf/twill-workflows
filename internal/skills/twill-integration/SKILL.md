---
name: twill-integration
description: "Integrate accepted changes into the specified target and verify the actual release candidate. Use for an assigned integration Activity with twill-activity, not as permission to publish or deploy."
compatibility: "Requires the sibling twill-activity 2.0.0 skill, current assignment and task inputs. Keep the bundle layout or resolve its links explicitly. Does not require a separate Twill service."
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../../language/LANGUAGE-MANIFEST.json"
  version: "1.1.0"
  layer: "subject"
  source-template: "A08"
disable-model-invocation: true
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../../language/README.en.md), [pinned manifest](../../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings, source precedence and required policies; this skill cannot redefine them.

# Solution integration

**Skill:** `twill-integration`. **Source clause namespace:** `A08` (traceability labels, not a required route slot or an additional Twill concept).

This skill supplies **what Result each subject WorkStep must produce and how to obtain/verify it**. It does not define how an Activity is processed, assign Roles, open FindingsWindow, approve itself, or select the next Activity. That behavior belongs to [twill-activity](../twill-activity/SKILL.md); the sequence belongs to the calling task-composition skill.

Read the [subject Contract clauses](references/contract.en.md) for applicable inputs, obligations, four gates, output fields and verification before doing subject Work. Bind them through [subject binding](../../references/subject-binding.en.md). During Preparation use its subject preparation requirements to concretize only the imminent execution; during Work use the selected steps below. If assigned Inspection or CorrectionReview, use the same subject criteria only within twill-activity's assigned operation.

A direct invocation can perform this subject Activity when the required inputs and assignment exist; it never silently starts the full code-development route. The ActivityTemplate descriptor is [subject.json](subject.json). Preserve its references in the existing `activity_template_ref` field.

## Goal and subject boundary

**Goal:** Combine the accepted change with the actual intended target and establish a release candidate that passes the prescribed full candidate verification.

**Included Scope:** Authorized merge/application, resulting combined source, build or candidate assembly, full configured candidate suite and release-ready identity.

**Excluded:** No new features or broad fixes found opportunistically, unchecked conflict resolution that changes behavior, assumed full coverage of all possible defects, or reopening all earlier Activities after a failure.

**Subject Result:** `A08-O1` — Verified release-candidate record. All IDs in this document are catalogue-local packaging identifiers, not additional Twill terms.

## Questions that produce subject decisions

These questions are work instruments, not new obligations or a recurring interview. Resolve them from named sources. Ask Customer for an actual clarification or decision only within the assigned authority; do not infer agreement. Reserve CustomerDecision (G53/C20/E21) for keep/replace after repeated ScopeDeviation. Record short factual answers and decisions in the subject output, not private deliberation.

| ID / question | Applicability | Sources | Record the answer as | If unknown or contradicted | Serves |
|---|---|---|---|---|---|
| <a id="A08-Q1"></a>**A08-Q1** — What exact source is being combined with what actual target revision? | Before effect | the effective implementation selection/the documentation result and actual target | Source-target-result identity chain | Do not merge into an assumed target; report mismatch and refresh affected planned checks. | A08-R1, A08-M1 |
| <a id="A08-Q2"></a>**A08-Q2** — What makes this suite the prescribed full candidate suite? | During Preparation and final check | Project test configuration and task rules | Selection, commands and coverage limits | Do not invent a universal suite; unavailable required checks remain unmet. | A08-R2, A08-M3 |
| <a id="A08-Q3"></a>**A08-Q3** — Does a conflict require changing an accepted obligation or only resolving representation? | When a merge conflict occurs | Accepted design, requirements and combined files | Conflict-resolution rationale | Do not use conflict resolution to add behavior; report out-of-contract conflict. | A08-R1, A08-M2 |
| <a id="A08-Q4"></a>**A08-Q4** — Which exact candidate will publication work publish, and what proves it is the tested one? | Before building/submitting | Build inputs and packaging configuration | Candidate identity/provenance and artifact checks | Do not rely on an unverified future rebuild. | A08-R3 |
| <a id="A08-Q5"></a>**A08-Q5** — What remains unverified about the combined result or its target use? | Before submission | Runs, observations and Contract | Readiness limits and required downstream inputs | State limits instead of blanket claims that all side effects are absent. | A08-R4 |

## Subject WorkSteps: required results and methods

<a id="A08-W1"></a>

### A08-W1 — Resolve integration source and target

**Entry:** Execution admitted.

**Inputs:** the effective implementation selection/the documentation result source, target and permissions.

**Action:** Read actual source/target revisions and any earlier operation effect. Confirm the planned target and permitted operation.

**Output:** Integration input record.

**Verification:** V1 current identities.

**Step completion:** No ambiguous source or uncertain repeated effect remains.

**Continuation:** W2.

**Serves:** A08-R1, A08-M1.

<a id="A08-W2"></a>

### A08-W2 — Perform authorized integration

**Entry:** W1 complete.

**Inputs:** Approved operation and identified inputs.

**Action:** Merge/apply actual changes. Resolve only allowed conflicts with reference to agreed behavior; observe the resulting combined revision.

**Output:** Combined source.

**Verification:** V1 actual operation/result and diff.

**Step completion:** Integration succeeded within Scope or exact failure is reported.

**Continuation:** W3 for valid combined source.

**Serves:** A08-R1, A08-M1, A08-M2.

<a id="A08-W3"></a>

### A08-W3 — Assemble the candidate

**Entry:** W2 complete.

**Inputs:** Combined source, build/config inputs.

**Action:** Build or assemble the publishable candidate using actual project tools. Record source, dependencies/config and artifact identity.

**Output:** Candidate and build provenance.

**Verification:** V3 identity/provenance.

**Step completion:** The intended publishable object is concrete and attributable.

**Continuation:** W4.

**Serves:** A08-R3.

<a id="A08-W4"></a>

### A08-W4 — Run complete prescribed candidate verification

**Entry:** W3 complete.

**Inputs:** Combined result, candidate, full suite selection.

**Action:** Execute the configured source/system/artifact checks at the levels agreed in Preparation. Record incomplete runs as incomplete; include preserved and new behavior.

**Output:** Full candidate Evidence.

**Verification:** V2/V3 actual outcomes and coverage.

**Step completion:** Every required candidate check is complete and successful, or original criteria remain unmet.

**Continuation:** W5 on success; otherwise report under Twill without reopening earlier Activities.

**Serves:** A08-R2, A08-R3, A08-M3.

<a id="A08-W5"></a>

### A08-W5 — Assess combined Goal and readiness

**Entry:** W4 complete.

**Inputs:** Goal examples, candidate Evidence and integration effects.

**Action:** Assess intended outcomes on the integrated result; state limits and release inputs, including applicable documentation and application means.

**Output:** Readiness judgment and publication inputs.

**Verification:** V4 semantic scope/Goal check.

**Step completion:** No known blocking contract violation is disguised as release-ready.

**Continuation:** W6.

**Serves:** A08-R4, A08-M2.

<a id="A08-W6"></a>

### A08-W6 — Identify the complete subject Result

**Entry:** W5 complete.

**Inputs:** Candidate record and retained upstream refs.

**Action:** Assemble the exact combined-source and publishable-candidate identities, build provenance, complete prescribed checks and Goal observations. Do not substitute an untested later build.

**Output:** A08-O1.

**Verification:** V1–V4 coherent revisions.

**Step completion:** Candidate, tests and readiness decision refer to the same result.

**Continuation:** Subject output assembled. Return to twill-activity for the assigned operation boundary; the calling composition selects subsequent Activities.

**Serves:** A08-R1, A08-R2, A08-R3, A08-R4.
