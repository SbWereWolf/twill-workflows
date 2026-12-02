---
name: twill-publication
description: "Publish the identified accepted candidate to the designated channel and verify consumer readback. Use for an assigned publication Activity with twill-activity; publication is not adoption."
compatibility: "Requires the sibling twill-activity 2.0.0 skill, current assignment and task inputs. Keep the bundle layout or resolve its links explicitly. Does not require a separate Twill service."
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../../language/LANGUAGE-MANIFEST.json"
  version: "1.1.0"
  layer: "subject"
  source-template: "A09"
disable-model-invocation: true
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../../language/README.en.md), [pinned manifest](../../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings, source precedence and required policies; this skill cannot redefine them.

# Version publication

**Skill:** `twill-publication`. **Source clause namespace:** `A09` (traceability labels, not a required route slot or an additional Twill concept).

This skill supplies **what Result each subject WorkStep must produce and how to obtain/verify it**. It does not define how an Activity is processed, assign Roles, open FindingsWindow, approve itself, or select the next Activity. That behavior belongs to [twill-activity](../twill-activity/SKILL.md); the sequence belongs to the calling task-composition skill.

Read the [subject Contract clauses](references/contract.en.md) for applicable inputs, obligations, four gates, output fields and verification before doing subject Work. Bind them through [subject binding](../../references/subject-binding.en.md). During Preparation use its subject preparation requirements to concretize only the imminent execution; during Work use the selected steps below. If assigned Inspection or CorrectionReview, use the same subject criteria only within twill-activity's assigned operation.

A direct invocation can perform this subject Activity when the required inputs and assignment exist; it never silently starts the full code-development route. The ActivityTemplate descriptor is [subject.json](subject.json). Preserve its references in the existing `activity_template_ref` field.

## Goal and subject boundary

**Goal:** Make the accepted candidate available as an identifiable version through the specified publication channel, and verify what a consumer can retrieve.

**Included Scope:** Publication of the accepted object, version/manifest identity and independent readback through the intended access path.

**Excluded:** No rebuilding different product content, reimplementation, automatic deployment/adoption claim, assumed success after a lost reply or deletion/cleanup policy beyond the supplied Contract.

**Subject Result:** `A09-O1` — Published-version record. All IDs in this document are catalogue-local packaging identifiers, not additional Twill terms.

## Questions that produce subject decisions

These questions are work instruments, not new obligations or a recurring interview. Resolve them from named sources. Ask Customer for an actual clarification or decision only within the assigned authority; do not infer agreement. Reserve CustomerDecision (G53/C20/E21) for keep/replace after repeated ScopeDeviation. Record short factual answers and decisions in the subject output, not private deliberation.

| ID / question | Applicability | Sources | Record the answer as | If unknown or contradicted | Serves |
|---|---|---|---|---|---|
| <a id="A09-Q1"></a>**A09-Q1** — Which accepted candidate identity must this channel expose? | Before publication | the accepted release candidate candidate manifest | Source-to-publication binding | Do not substitute a latest build or inferred version. | A09-R1, A09-M3 |
| <a id="A09-Q2"></a>**A09-Q2** — How will a consumer retrieve it and prove the identity? | During planning and readback | Real channel protocol and intended consumer path | Readback method and observed identity | Report unavailable readback; successful upload alone is insufficient. | A09-R2 |
| <a id="A09-Q3"></a>**A09-Q3** — Was the publication effect already achieved despite a missing response? | Only after uncertain response | Actual channel state and prior operation identity | Observed effect and safe continuation basis | Do not blindly retry or claim completion. | A09-M2 |
| <a id="A09-Q4"></a>**A09-Q4** — Do release metadata and instructions claim only accepted features and supported environments? | When writing release record | the documentation result/the accepted release candidate and accepted requirements | Accurate version/usage record | Correct unsupported claims within existing obligations; do not add features. | A09-R3 |
| <a id="A09-Q5"></a>**A09-Q5** — What evidence is still needed for Adoption? | Before Handoff | Publication result and adoption work target needs | Retrieval refs and explicit no-use-yet limit | Do not label publication as deployment or Customer adoption. | A09-R4 |

## Subject WorkSteps: required results and methods

<a id="A09-W1"></a>

### A09-W1 — Resolve candidate and actual channel state

**Entry:** Execution admitted.

**Inputs:** the accepted release candidate candidate, channel/version and authority.

**Action:** Verify input identity and inspect target/pre-existing publication. Resolve uncertain prior effect before attempting a repeat.

**Output:** Publication context.

**Verification:** V1 target access and candidate identity.

**Step completion:** The intended operation and actual state are known.

**Continuation:** W2 if effect needed; W3 if already achieved and identity must be verified.

**Serves:** A09-R1, A09-M1, A09-M2.

<a id="A09-W2"></a>

### A09-W2 — Publish the accepted object

**Entry:** W1 effect needed.

**Inputs:** Authorized publication operation and unchanged candidate.

**Action:** Use the real channel facility to publish the object and required manifest. Do not rebuild product content or infer success from intent.

**Output:** Actual publication response/state.

**Verification:** V1 actual effect observation.

**Step completion:** Publication is observed or exact uncertainty/failure is recorded.

**Continuation:** W3 only when state can be inspected.

**Serves:** A09-R1, A09-M1, A09-M3.

<a id="A09-W3"></a>

### A09-W3 — Read back through consumer access

**Entry:** Publication state inspectable.

**Inputs:** Channel location and retrieval means.

**Action:** Retrieve the published object independently of the upload buffer. Compare with the accepted release candidate using the agreed identity method.

**Output:** Readback Evidence.

**Verification:** V2 exact identity comparison.

**Step completion:** Correct candidate is retrievable; mismatch remains unmet DoD.

**Continuation:** W4 on match.

**Serves:** A09-R2, A09-M3.

<a id="A09-W4"></a>

### A09-W4 — Check release metadata

**Entry:** W3 match.

**Inputs:** Release manifest and accepted documentation.

**Action:** Check version, artifact refs, application/use information and environment claims. Retain original accepted source provenance.

**Output:** Release metadata audit.

**Verification:** V3 links and semantic accuracy.

**Step completion:** No metadata claim exceeds accepted behavior.

**Continuation:** W5.

**Serves:** A09-R3.

<a id="A09-W5"></a>

### A09-W5 — Prepare Adoption inputs

**Entry:** W4 complete.

**Inputs:** Published location, identity and release metadata.

**Action:** Describe what is now available and what target use has not been performed. Retain concrete retrieval and application refs.

**Output:** A09-O1 draft.

**Verification:** V4 boundary and next-input sufficiency.

**Step completion:** adoption work can identify and obtain the release without assuming installation.

**Continuation:** W6.

**Serves:** A09-R4.

<a id="A09-W6"></a>

### A09-W6 — Identify the complete subject Result

**Entry:** W5 complete.

**Inputs:** Readback, manifest and actual observations.

**Action:** Assemble the published-object identity, consumer readback and designated channel facts; distinguish local, test and public availability and do not claim unperformed target use.

**Output:** A09-O1.

**Verification:** V1–V4.

**Step completion:** Published identity and limits are attributable.

**Continuation:** Subject output assembled. Return to twill-activity for the assigned operation boundary; the calling composition selects subsequent Activities.

**Serves:** A09-R1, A09-R2, A09-R3, A09-R4.
