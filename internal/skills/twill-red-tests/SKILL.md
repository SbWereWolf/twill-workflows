---
name: twill-red-tests
description: "Create executable checks for new required behavior and establish meaningful RED on the unchanged product baseline. Use for an assigned verification-development Activity with twill-activity."
compatibility: "Requires the sibling twill-activity 2.0.0 skill, current assignment and task inputs. Keep the bundle layout or resolve its links explicitly. Does not require a separate Twill service."
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../../language/LANGUAGE-MANIFEST.json"
  version: "1.1.0"
  layer: "subject"
  source-template: "A04"
disable-model-invocation: true
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../../language/README.en.md), [pinned manifest](../../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings, source precedence and required policies; this skill cannot redefine them.

# RED verification development

**Skill:** `twill-red-tests`. **Source clause namespace:** `A04` (traceability labels, not a required route slot or an additional Twill concept).

This skill supplies **what Result each subject WorkStep must produce and how to obtain/verify it**. It does not define how an Activity is processed, assign Roles, open FindingsWindow, approve itself, or select the next Activity. That behavior belongs to [twill-activity](../twill-activity/SKILL.md); the sequence belongs to the calling task-composition skill.

Read the [subject Contract clauses](references/contract.en.md) for applicable inputs, obligations, four gates, output fields and verification before doing subject Work. Bind them through [subject binding](../../references/subject-binding.en.md). During Preparation use its subject preparation requirements to concretize only the imminent execution; during Work use the selected steps below. If assigned Inspection or CorrectionReview, use the same subject criteria only within twill-activity's assigned operation.

A direct invocation can perform this subject Activity when the required inputs and assignment exist; it never silently starts the full code-development route. The ActivityTemplate descriptor is [subject.json](subject.json). Preserve its references in the existing `activity_template_ref` field.

## Goal and subject boundary

**Goal:** Create executable checks that meaningfully demonstrate the absence of each newly required behavior on the identified product baseline.

**Included Scope:** New requirement checks, necessary fixtures, oracle justification, real runner commands and RED evidence. Preserve the product and accepted expectations.

**Excluded:** No feature implementation, deliberate product breakage, false assertions, suppressed environment faults, full test-system redesign or making legacy fulfilled behavior artificially RED.

**Subject Result:** `A04-O1` — RED verification bundle. All IDs in this document are catalogue-local packaging identifiers, not additional Twill terms.

## Questions that produce subject decisions

These questions are work instruments, not new obligations or a recurring interview. Resolve them from named sources. Ask Customer for an actual clarification or decision only within the assigned authority; do not infer agreement. Reserve CustomerDecision (G53/C20/E21) for keep/replace after repeated ScopeDeviation. Record short factual answers and decisions in the subject output, not private deliberation.

| ID / question | Applicability | Sources | Record the answer as | If unknown or contradicted | Serves |
|---|---|---|---|---|---|
| <a id="A04-Q1"></a>**A04-Q1** — What observation will be wrong before implementation and correct after it? | For each new Requirement | the accepted RequirementsBaseline examples, the accepted SolutionDesign contracts | Check intent and expected value/state | Record missing oracle detail; do not guess a favorable output. | A04-R1, A04-M2 |
| <a id="A04-Q2"></a>**A04-Q2** — Why does this failure prove absence of the required property rather than a broken test setup? | For each RED observation | Runner output, baseline behavior, check code | Failure classification and discriminating assertion | Treat inconclusive/environment failure as not established RED. | A04-R2, A04-M3 |
| <a id="A04-Q3"></a>**A04-Q3** — Where is the expected answer derived independently of the new code? | For each oracle | Requirement, approved example, independent computation | Oracle basis in verification map | Do not substitute current product output for the required answer. | A04-R1, A04-M2 |
| <a id="A04-Q4"></a>**A04-Q4** — Which actual command exercises these exact check files and fixtures? | When constructing the runner | Repository config, installed tools, captured invocation | Command/preconditions record | Report missing capability or perform only setup authorized by this Contract. | A04-R3 |
| <a id="A04-Q5"></a>**A04-Q5** — What must remain unchanged between RED and GREEN? | Before submitting | Baseline and accepted check expectations | Product identity and verification-contract fingerprint | Reject product modifications to force RED or unsupported expectation drift. | A04-R4, A04-M1 |

## Subject WorkSteps: required results and methods

<a id="A04-W1"></a>

### A04-W1 — Translate requirements into discriminating cases

**Entry:** Execution admitted.

**Inputs:** the accepted RequirementsBaseline and the accepted SolutionDesign.

**Action:** Select normal/error/boundary cases needed by each new Requirement. Record expected observations and independent oracle basis; omit unrelated expansion.

**Output:** Requirement-to-case map.

**Verification:** V1 semantic coverage.

**Step completion:** Each new obligation has a justified way to fail meaningfully before implementation.

**Continuation:** W2.

**Serves:** A04-R1, A04-M2.

<a id="A04-W2"></a>

### A04-W2 — Establish baseline and runner context

**Entry:** W1 complete.

**Inputs:** the current-state dossier baseline, actual test facilities.

**Action:** Identify product bytes/revision and environment. Resolve actual runner invocation or construct the authorized minimal runner. Do not edit production behavior.

**Output:** Baseline/runner context.

**Verification:** V3/V4 identity and capability checks.

**Step completion:** The baseline can be exercised without claiming future tests already exist.

**Continuation:** W3.

**Serves:** A04-R3, A04-R4, A04-M1.

<a id="A04-W3"></a>

### A04-W3 — Implement checks and necessary fixtures

**Entry:** W2 complete.

**Inputs:** Case map and test facilities.

**Action:** Write tests and fixture inputs; make assertions on required observations. Keep production implementation unchanged and expected values attributable to the oracle.

**Output:** Check sources and fixtures.

**Verification:** Static check-to-Requirement/oracle review.

**Step completion:** Checks compile/load under their real runner; product identity retained.

**Continuation:** W4.

**Serves:** A04-R1, A04-R3, A04-M1, A04-M2.

<a id="A04-W4"></a>

### A04-W4 — Run and classify RED

**Entry:** W3 complete.

**Inputs:** Exact baseline and check versions.

**Action:** Execute actual commands. For each check record output and determine whether the specific expected missing behavior caused failure. Do not count unrelated errors.

**Output:** Per-check RED Evidence.

**Verification:** V2 failure classification.

**Step completion:** Every prescribed check has valid RED, or an exact unmet criterion is reported.

**Continuation:** W5 when RED established; otherwise only authorized current Work, not false success.

**Serves:** A04-R2, A04-M3.

<a id="A04-W5"></a>

### A04-W5 — Freeze the proposed verification expectations

**Entry:** W4 complete.

**Inputs:** Check sources, oracle map, runner context.

**Action:** Prepare the verification-contract record: expected behavior, file/fixture identities, commands, baseline binding. Product diff must not include the new feature.

**Output:** A04-O1 draft check bundle.

**Verification:** V4 identity/diff comparison.

**Step completion:** implementation work can detect expectation changes and reproduce the planned checks.

**Continuation:** W6.

**Serves:** A04-R3, A04-R4, A04-M1.

<a id="A04-W6"></a>

### A04-W6 — Identify the complete subject Result

**Entry:** W5 complete.

**Inputs:** Bundle and requirement map.

**Action:** Identify the check sources, oracle expectations, baseline and actual RED observations as one check bundle. Include V1–V4 Evidence and limits; drafting the bundle does not itself freeze or accept it.

**Output:** A04-O1 with V1–V4.

**Verification:** Self-check complete links and reported outcomes.

**Step completion:** No false RED or unexecuted command is claimed as observed.

**Continuation:** Subject output assembled. Return to twill-activity for the assigned operation boundary; the calling composition selects subsequent Activities.

**Serves:** A04-R1, A04-R2, A04-R3, A04-R4, A04-M3.
