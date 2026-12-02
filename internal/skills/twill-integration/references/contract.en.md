# Solution integration — subject Contract clauses

Definitions and processing rules are owned by [twill-activity](../../twill-activity/SKILL.md). These are the **subject-specific input/output conditions, work-method obligations and verification requirements**, not another WorkProtocol. Read the subject algorithm in [SKILL.md](../SKILL.md). A selected criterion is instantiated for this Task; its presence here is not evidence of fulfillment.

## Inputs

| Input | Producer/source | Needed by | Use |
|---|---|---|---|
| Accepted effective implementation and documentation | the effective implementation selection, the documentation result | Preparation | Use explicit effective refs even after approved unchanged results. |
| Requirements, preservation and accepted verification | the accepted RequirementsBaseline, the current-state dossier, the accepted RED verification bundle | Preparation | Define both new and retained behavior. |
| Integration target, permissions, build and candidate verification facilities | Task/environment | Preparation then confirm before effect | Target can advance; capture actual version at use rather than assume it equals the current-state dossier. |

An incoming reference denotes a specific accepted revision where required. Stated assumptions are not observations. The calling composition identifies producers; external readiness is checked independently of earlier Acceptance.

## Result obligations

<a id="A08-R1"></a>

### A08-R1

The authorized changes are actually integrated into the intended target and combined source is identifiable.

**Observable output:** Merge/application records and combined revision.

<a id="A08-R2"></a>

### A08-R2

The prescribed full candidate suite establishes new and preserved behavior on the combined result.

**Observable output:** Complete candidate checks with actual selection and outcomes.

<a id="A08-R3"></a>

### A08-R3

The publishable candidate is identified, bound to the verified source/build inputs and checked at the required artifact level.

**Observable output:** Candidate identity and provenance; no unchecked reconstruction for publication.

<a id="A08-R4"></a>

### A08-R4

Integration risks, unresolved effects and release-readiness limits are explicit; output suffices for controlled publication.

**Observable output:** Candidate readiness record and required documentation/installation refs.

## Method obligations

<a id="A08-M1"></a>

### A08-M1

Inspect actual target and prior effect before retrying; use only authorized merge/application operations and preserve recorded source identity.

<a id="A08-M2"></a>

### A08-M2

Resolve conflicts only to preserve agreed behavior; unexpected unrelated defects are not permission for universal remediation.

<a id="A08-M3"></a>

### A08-M3

Run the prescribed full candidate checks on the combined result; incomplete runs and old pre-merge GREEN do not prove candidate acceptance.

Method requirements constrain acquisition of a trustworthy Result. They do not authorize a preferred technology, a broader product goal, or extra mandatory work.

## Subject requirements for Preparation

1. Resolve the integration target, source change and allowed merge/application policy. Identify how conflict resolution stays inside accepted obligations.

2. Determine the actual prescribed full candidate test selection from project configuration and explicit task rules; document coverage and limitations. Do not equate an arbitrary command with a full suite.

3. Specify candidate identity/build provenance and which artifact will be published. If downstream packaging would change executable content, resolve how the final publishable candidate is verified here rather than publish an untested rebuild.

These are subject-specific preparation requirements. Admission, plan agreement and phase transitions belong to twill-activity.

## Subject entry and exit conditions

### Preparation.DoR

Inherit [C-PDOR1](../../../references/common-gates.en.md#C-PDOR1), [C-PDOR2](../../../references/common-gates.en.md#C-PDOR2). Add:

<a id="A08-PDOR1"></a>

#### A08-PDOR1

**Obligation:** A08-R1.

**Condition:** Accepted effective source and documentation/applicability records exist, including valid unchanged-result references.

**VerificationMethod — mechanical:** Resolve the effective implementation selection/the documentation result and relevant upstream refs.

**Expected Evidence:** Input identity map.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A08-PDOR2"></a>

#### A08-PDOR2

**Obligation:** A08-R2,A08-R3.

**Condition:** Target, allowed integration means and actual build/test configuration are discoverable for planning.

**VerificationMethod — joint:** Inspect target and runner metadata without claiming merge success.

**Expected Evidence:** Target/facility plan.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Preparation.DoD

Inherit [C-PDOD1](../../../references/common-gates.en.md#C-PDOD1), [C-PDOD2](../../../references/common-gates.en.md#C-PDOD2). Add:

<a id="A08-PDOD1"></a>

#### A08-PDOD1

**Obligation:** A08-R1,A08-R4.

**Condition:** The plan specifies source/target, authorized effect, conflict boundary, next artifact and partial-effect observations.

**VerificationMethod — semantic:** Review application and failure handling within Scope.

**Expected Evidence:** ExecutionPlan and conditions.

**Evaluator:** Reviewer.

<a id="A08-PDOD2"></a>

#### A08-PDOD2

**Obligation:** A08-R2,A08-R3.

**Condition:** The full prescribed suite and source-to-publishable-candidate identity checks are concrete, with known coverage limits.

**VerificationMethod — joint:** Resolve actual commands/config and artifact selection.

**Expected Evidence:** Candidate verification/build plan.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Execution.DoR

Inherit [C-EDOR1](../../../references/common-gates.en.md#C-EDOR1), [C-EDOR2](../../../references/common-gates.en.md#C-EDOR2). Add:

<a id="A08-EDOR1"></a>

#### A08-EDOR1

**Obligation:** A08-M1.

**Condition:** Target/source refs and effect permissions are current, and uncertain prior integration effects are resolved.

**VerificationMethod — joint:** Read actual target/head and prior operation facts.

**Expected Evidence:** Current target identity/authority.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A08-EDOR2"></a>

#### A08-EDOR2

**Obligation:** A08-R2,A08-R3.

**Condition:** The necessary build/check facilities and prescribed complete suite are available for this candidate.

**VerificationMethod — mechanical:** Confirm tools/config/selection and input artifacts.

**Expected Evidence:** Readiness Evidence; not old GREEN.

**Evaluator:** Harness or authorized mechanical checker.

### Execution.DoD

Inherit [C-EDOD1](../../../references/common-gates.en.md#C-EDOD1), [C-EDOD2](../../../references/common-gates.en.md#C-EDOD2). Add:

<a id="A08-EDOD1"></a>

#### A08-EDOD1

**Obligation:** A08-R1.

**Condition:** Combined source reflects the intended integration into the identified target.

**VerificationMethod — joint:** Observe merge/apply outcome and review actual combined diff.

**Expected Evidence:** V1 target/source/combined identity.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A08-EDOD2"></a>

#### A08-EDOD2

**Obligation:** A08-R2.

**Condition:** The prescribed full candidate suite completed successfully on the combined result with actual suite selection visible.

**VerificationMethod — joint:** Run configured candidate commands; inspect preserved/new behavior coverage.

**Expected Evidence:** V2 completed runs, selection and limits.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A08-EDOD3"></a>

#### A08-EDOD3

**Obligation:** A08-R3.

**Condition:** The artifact to publish is identified and linked to the checked source/build inputs; required artifact tests succeeded.

**VerificationMethod — joint:** Build/assemble, record identities and perform planned artifact verification.

**Expected Evidence:** V3 candidate manifest/provenance and checks.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A08-EDOD4"></a>

#### A08-EDOD4

**Obligation:** A08-R4.

**Condition:** Candidate readiness and material limitations are stated; publication receives the actual verified object, not a plan to recreate it.

**VerificationMethod — semantic:** Assess delivery inputs and known risks against Contract.

**Expected Evidence:** V4 readiness judgment and retained inputs.

**Evaluator:** Reviewer.

## Verification and subject review criteria

| ID | Kind | Procedure | Binding |
|---|---|---|---|
| <a id="A08-V1"></a>**A08-V1** | joint | Observe source/target integration and inspect resulting combined change. | Actual source, actual target, combined revision |
| <a id="A08-V2"></a>**A08-V2** | joint | Run prescribed full candidate selection and inspect coverage of new/preserved obligations. | Combined result + actual suite/config/environment |
| <a id="A08-V3"></a>**A08-V3** | joint | Bind candidate to build inputs and perform prescribed artifact-level checks. | Candidate bytes/external identity and provenance |
| <a id="A08-V4"></a>**A08-V4** | semantic | Assess integrated Goal and publication readiness with explicit limits. | Candidate, requirements, documentation and operational inputs |

**Subject questions for the assigned Reviewer:**

- Is the full prescribed suite actually complete, including retained behavior?

- Are source and artifact checks bound to the integrated candidate, not a feature branch?

- Can publication consume the tested candidate without recreating untested behavior?

Inspection and CorrectionReview authority are defined only in twill-activity; this section supplies subject verification criteria.

## Result payload

<a id="A08-O1"></a>

### A08-O1 — Verified release-candidate record

Use the existing Twill Result record and attach this subject payload or equivalent real artifacts. These field names are packaging guidance, not a host schema:

| Field | Required meaning |
|---|---|
| `integration` | Source ref, target before, operation, actual target after and conflict decisions |
| `candidate` | Publishable object identity, location, source/build-input binding |
| `full_verification` | Commands/config selection, new and preservation checks, outcomes and limits |
| `goal_and_effects` | Integrated Goal observation, known effects and acceptance grounds |
| `publication_inputs` | Candidate manifest, required documentation, packaging/application refs |
| `decision_and_limits` | Actual candidate acceptance ref when available; no invented release approval |

All payload claims point to actual artifacts/Evidence and their versions. A proposed output is not accepted. Use the [record mapping](../../../references/record-mapping.en.md) and [subject payload scaffold](../../../assets/subject-result.template.json); do not invent receipts.

## Subject branches and Evidence applicability

**Permitted unchanged/skip behavior:** No template-authorized content skip. A technically empty merge still needs the specified combined-state and candidate Evidence.

**Other exceptions:** A moving target requires checking applicability of affected input/Evidence before the permitted operation; it does not grant new Requirements. Failed candidate checks are not publication permission and do not reopen earlier accepted Activities automatically. Follow twill-activity; report missing recovery authority rather than invent a release repair loop.

**When Evidence becomes inapplicable:** Target advance, merge resolution, source/build/dependency/config changes invalidate relevant candidate Evidence. A candidate rebuilt with differing bytes needs its declared identity/verification basis; prior tests do not transfer by name.
