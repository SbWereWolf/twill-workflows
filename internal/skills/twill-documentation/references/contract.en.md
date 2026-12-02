# Solution documentation — subject Contract clauses

Definitions and processing rules are owned by [twill-activity](../../twill-activity/SKILL.md). These are the **subject-specific input/output conditions, work-method obligations and verification requirements**, not another WorkProtocol. Read the subject algorithm in [SKILL.md](../SKILL.md). A selected criterion is instantiated for this Task; its presence here is not evidence of fulfillment.

## Inputs

| Input | Producer/source | Needed by | Use |
|---|---|---|---|
| Requirements and goal examples | the accepted RequirementsBaseline | Preparation | Documentation must cover the accepted obligations. |
| Original Task baseline | the current-state dossier | Preparation | Determines whether code changed across the Task. |
| Effective solution and applicable checks | the effective implementation selection and the accepted RED verification bundle | Preparation | May be the original the identified GREEN implementation source after an approved unchanged result. |
| Existing user/maintenance documentation | Task repository/document sources | Preparation | Reuse accurate sections; absence is an observation, not a new publication system. |

An incoming reference denotes a specific accepted revision where required. Stated assumptions are not observations. The calling composition identifies producers; external readiness is checked independently of earlier Acceptance.

## Result obligations

<a id="A07-R1"></a>

### A07-R1

Applicability is established from code changes over the whole Task, relative to the declared starting baseline.

**Observable output:** Task-wide code diff classification, not just the latest Activity diff.

<a id="A07-R2"></a>

### A07-R2

On the applicable branch, every Requirement maps to existing or updated identifiable documentation.

**Observable output:** Requirement-to-section map with resolvable anchors/refs.

<a id="A07-R3"></a>

### A07-R3

Applicable documentation reflects requirements and observed behavior, including necessary usage and maintenance instructions.

**Observable output:** Consistent text and evidence of documented examples/actions.

<a id="A07-R4"></a>

### A07-R4

The next Activity receives effective source, documentation identity or valid no-code-change grounds, with all necessary retained inputs.

**Observable output:** Documentation/applicability record; no empty missing handoff.

## Method obligations

<a id="A07-M1"></a>

### A07-M1

Reuse correct documentation. Write only necessary changes; do not make every Requirement produce new prose.

<a id="A07-M2"></a>

### A07-M2

Check actual behavior from the effective implementation and agreed observations, not merely the author's intended behavior.

<a id="A07-M3"></a>

### A07-M3

No-code-change skipping requires the agreed Task-wide basis and review. An unchanged the effective implementation selection alone is not that basis.

Method requirements constrain acquisition of a trustworthy Result. They do not authorize a preferred technology, a broader product goal, or extra mandatory work.

## Subject requirements for Preparation

1. Compare effective source to the Task starting baseline to assess code-change applicability. Do not compare only the identified GREEN implementation and the effective implementation selection or rely on the name of the previous disposition.

2. Plan the minimal Requirement-to-section mapping and user/maintenance actions to check. Existing correct text can satisfy an obligation.

3. Concretize both permitted branches: documentation work when code changed, or a reviewed no-code-change result that passes all retained inputs onward. No new Twill skip state.

These are subject-specific preparation requirements. Admission, plan agreement and phase transitions belong to twill-activity.

## Subject entry and exit conditions

### Preparation.DoR

Inherit [C-PDOR1](../../../references/common-gates.en.md#C-PDOR1), [C-PDOR2](../../../references/common-gates.en.md#C-PDOR2). Add:

<a id="A07-PDOR1"></a>

#### A07-PDOR1

**Obligation:** A07-R1.

**Condition:** Effective source from the effective implementation selection and initial Task baseline from the current-state dossier are accessible; a no-opportunity refactor result is a valid source reference.

**VerificationMethod — mechanical:** Resolve both revision identities.

**Expected Evidence:** Source/baseline refs.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A07-PDOR2"></a>

#### A07-PDOR2

**Obligation:** A07-R2.

**Condition:** Requirements, existing documentation locations and behavior Evidence are available to plan coverage.

**VerificationMethod — joint:** Read input inventory without requiring finished documentation.

**Expected Evidence:** Input mapping and missing-source limits.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Preparation.DoD

Inherit [C-PDOD1](../../../references/common-gates.en.md#C-PDOD1), [C-PDOD2](../../../references/common-gates.en.md#C-PDOD2). Add:

<a id="A07-PDOD1"></a>

#### A07-PDOD1

**Obligation:** A07-R1,A07-R4.

**Condition:** The plan defines Task-wide code applicability and an accounted no-code-change branch, not a skip based on the effective implementation selection alone.

**VerificationMethod — joint:** Inspect comparison range and branch payload.

**Expected Evidence:** Applicability plan.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A07-PDOD2"></a>

#### A07-PDOD2

**Obligation:** A07-R2,A07-R3.

**Condition:** Applicable branch specifies Requirement-to-section coverage and how documented actions will be validated without needless rewrites.

**VerificationMethod — semantic:** Review mapping procedure and action verification.

**Expected Evidence:** Reviewed plan and concrete verification methods.

**Evaluator:** Reviewer.

### Execution.DoR

Inherit [C-EDOR1](../../../references/common-gates.en.md#C-EDOR1), [C-EDOR2](../../../references/common-gates.en.md#C-EDOR2). Add:

<a id="A07-EDOR1"></a>

#### A07-EDOR1

**Obligation:** A07-R1.

**Condition:** Both source revisions and the code/doc classification needed for the Task-wide comparison are available.

**VerificationMethod — mechanical:** Read diff/manifest inputs.

**Expected Evidence:** Baseline/effective-source identity.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A07-EDOR2"></a>

#### A07-EDOR2

**Obligation:** A07-R2,A07-R3.

**Condition:** For documentation work, Requirement refs, target sections or permitted creation locations, and behavior observations are accessible; for skip, actual no-code-change grounds are available.

**VerificationMethod — joint:** Resolve branch-specific inputs and authority.

**Expected Evidence:** Applicable source/readback/decision refs.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Execution.DoD

Inherit [C-EDOD1](../../../references/common-gates.en.md#C-EDOD1), [C-EDOD2](../../../references/common-gates.en.md#C-EDOD2). Add:

<a id="A07-EDOD1"></a>

#### A07-EDOD1

**Obligation:** A07-R1.

**Condition:** Applicability is justified by Task-wide code changes; an unchanged refactor does not conceal earlier implementation changes.

**VerificationMethod — joint:** Compare effective source against the current-state dossier starting baseline and inspect code classification.

**Expected Evidence:** V1 applicability record.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A07-EDOD2"></a>

#### A07-EDOD2

**Obligation:** A07-R2.

**Condition:** On the applicable branch, every Requirement has a resolvable documentation section; existing accurate sections count.

**VerificationMethod — mechanical:** Validate Requirement coverage and section identities.

**Expected Evidence:** V2 documentation map. Explicit no-code branch records inapplicability, not fictitious coverage.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A07-EDOD3"></a>

#### A07-EDOD3

**Obligation:** A07-R3.

**Condition:** Applicable text matches accepted behavior and necessary use/maintenance actions are checked as planned.

**VerificationMethod — joint:** Compare text to requirements/tests and execute or observe specified examples.

**Expected Evidence:** V3 semantic review and actual example outputs.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A07-EDOD4"></a>

#### A07-EDOD4

**Obligation:** A07-R4.

**Condition:** The documentation/applicability result and effective source are versioned and sufficient for integration.

**VerificationMethod — joint:** Resolve handoff fields; ensure docs changes did not silently alter product code.

**Expected Evidence:** V4 output identity and branch grounds.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

## Verification and subject review criteria

| ID | Kind | Procedure | Binding |
|---|---|---|---|
| <a id="A07-V1"></a>**A07-V1** | joint | Compare Task-wide code delta and assess correct applicability. | the current-state dossier original baseline → the effective implementation selection effective source |
| <a id="A07-V2"></a>**A07-V2** | mechanical | Check Requirement coverage and section references, allowing unchanged text. | Requirements set and documentation revision |
| <a id="A07-V3"></a>**A07-V3** | joint | Compare text to required/observed behavior and verify prescribed examples. | Docs + effective implementation + example context |
| <a id="A07-V4"></a>**A07-V4** | joint | Verify complete next-input record and absence of unreviewed product changes. | Documentation result and selected source |

**Subject questions for the assigned Reviewer:**

- Is skip based on the whole Task rather than the last refactoring step?

- Do section links actually explain the Requirement, not merely mention its ID?

- Are examples observed, and does the effective code remain the accepted code?

Inspection and CorrectionReview authority are defined only in twill-activity; this section supplies subject verification criteria.

## Result payload

<a id="A07-O1"></a>

### A07-O1 — Documentation and applicability record

Use the existing Twill Result record and attach this subject payload or equivalent real artifacts. These field names are packaging guidance, not a host schema:

| Field | Required meaning |
|---|---|
| `task_change_comparison` | Starting revision, effective revision, code/doc classification and actual diff Evidence |
| `disposition` | Documented / unchanged-no-code; packaging labels, not new Twill states |
| `requirement_sections` | Requirement ID → document revision/section; reused or updated |
| `behavior_evidence` | Assertions/actions in text → test/observation refs |
| `documentation_ref` | Updated or retained documentation identity with applicability grounds |
| `effective_source_ref` | Selected implementation, plus docs-only changes if present; retained the effective implementation selection source identity |

All payload claims point to actual artifacts/Evidence and their versions. A proposed output is not accepted. Use the [record mapping](../../../references/record-mapping.en.md) and [subject payload scaffold](../../../assets/subject-result.template.json); do not invent receipts.

## Subject branches and Evidence applicability

**Permitted unchanged/skip behavior:** Allowed only on demonstrated no-code-change grounds relative to the Task baseline and Reviewer confirmation. Already sufficient text with code changes is an unchanged-text result with complete Requirement mapping, not a no-code skip.

**Other exceptions:** No code changes permits only the existing reviewed skip rule, not arbitrary omission. If a documentation edit exposes a product contradiction, do not silently fix product behavior under this Activity. Record the applicable conflict using Twill.

**When Evidence becomes inapplicable:** Changed implementation behavior, requirements, doc sections or documented environment invalidate affected semantic/example Evidence. the effective implementation selection unchanged disposition does not invalidate Task-wide implementation changes.
