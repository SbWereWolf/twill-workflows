# RED verification development — subject Contract clauses

Definitions and processing rules are owned by [twill-activity](../../twill-activity/SKILL.md). These are the **subject-specific input/output conditions, work-method obligations and verification requirements**, not another WorkProtocol. Read the subject algorithm in [SKILL.md](../SKILL.md). A selected criterion is instantiated for this Task; its presence here is not evidence of fulfillment.

## Inputs

| Input | Producer/source | Needed by | Use |
|---|---|---|---|
| Accepted requirements and goal examples | the accepted RequirementsBaseline | Preparation | Define expected behavior independently of implementation. |
| Baseline and preservation facts | the current-state dossier | Preparation | Define the unchanged product and existing interfaces. |
| Accepted SolutionDesign | the accepted SolutionDesign | Preparation | Define behavior contracts and verification seams. |
| Available test facilities and allowed execution access | Task environment | Execution | Resolve actual runners; tests/commands may be created by this Activity. |

An incoming reference denotes a specific accepted revision where required. Stated assumptions are not observations. The calling composition identifies producers; external readiness is checked independently of earlier Acceptance.

## Result obligations

<a id="A04-R1"></a>

### A04-R1

Every new Requirement has at least one executable check with a justified oracle and traceable identity.

**Observable output:** Requirement-to-check map and test sources.

<a id="A04-R2"></a>

### A04-R2

The prescribed new-behavior checks fail on the unchanged baseline for the expected missing behavior, not runner or environment failure.

**Observable output:** Per-check RED observations and failure classification.

<a id="A04-R3"></a>

### A04-R3

Concrete commands, necessary fixtures and execution prerequisites are delivered, usable without the author's chat history.

**Observable output:** Verified runner instructions and context.

<a id="A04-R4"></a>

### A04-R4

Accepted check expectations and baseline/test identities can be preserved and compared during GREEN.

**Observable output:** Verification-contract record and hashes/revisions.

## Method obligations

<a id="A04-M1"></a>

### A04-M1

Keep product behavior unchanged during RED; necessary test-only changes are distinguishable from product modifications.

<a id="A04-M2"></a>

### A04-M2

Derive expected outcomes from Requirement/Goal evidence, not by copying the function under test; validate why a failing check discriminates the required property.

<a id="A04-M3"></a>

### A04-M3

Do not count syntax/import/connectivity errors as RED, weaken expectations, or manufacture failure for behavior that is already fulfilled.

Method requirements constrain acquisition of a trustworthy Result. They do not authorize a preferred technology, a broader product goal, or extra mandatory work.

## Subject requirements for Preparation

1. Map new Requirements to observations and oracle sources; distinguish preserving legacy behavior from proving new missing behavior.

2. Choose actual test facilities or the necessary local check construction within Scope. State how commands will be discovered, created and confirmed; do not require nonexistent future test bytes.

3. Define the product baseline identity, each expected meaningful failure and the classification procedure for runner/environment errors. Plan how check expectations will be preserved through GREEN.

These are subject-specific preparation requirements. Admission, plan agreement and phase transitions belong to twill-activity.

## Subject entry and exit conditions

### Preparation.DoR

Inherit [C-PDOR1](../../../references/common-gates.en.md#C-PDOR1), [C-PDOR2](../../../references/common-gates.en.md#C-PDOR2). Add:

<a id="A04-PDOR1"></a>

#### A04-PDOR1

**Obligation:** A04-R1.

**Condition:** Accepted the accepted RequirementsBaseline/the current-state dossier/the accepted SolutionDesign outputs identify new behavior, initial product and verification seams.

**VerificationMethod — joint:** Resolve required refs and map the new requirement set.

**Expected Evidence:** Input revision map.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A04-PDOR2"></a>

#### A04-PDOR2

**Obligation:** A04-R3.

**Condition:** Available check facilities can be identified and scoped; finished tests or their commands are not required yet.

**VerificationMethod — semantic:** Inspect existing runner metadata or authorized check creation means.

**Expected Evidence:** Facility/access plan.

**Evaluator:** Reviewer.

### Preparation.DoD

Inherit [C-PDOD1](../../../references/common-gates.en.md#C-PDOD1), [C-PDOD2](../../../references/common-gates.en.md#C-PDOD2). Add:

<a id="A04-PDOD1"></a>

#### A04-PDOD1

**Obligation:** A04-R1,A04-R2.

**Condition:** The plan defines check intent/oracle and expected missing-behavior failure for each new Requirement.

**VerificationMethod — semantic:** Review planned distinguishing examples and failure meanings.

**Expected Evidence:** Verification design within ExecutionPlan.

**Evaluator:** Reviewer.

<a id="A04-PDOD2"></a>

#### A04-PDOD2

**Obligation:** A04-R3,A04-R4.

**Condition:** The plan states how to make runnable commands and bind baseline/test identities without changing the product.

**VerificationMethod — joint:** Inspect command discovery and identity procedures.

**Expected Evidence:** Concrete gate definitions and evidence plan.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Execution.DoR

Inherit [C-EDOR1](../../../references/common-gates.en.md#C-EDOR1), [C-EDOR2](../../../references/common-gates.en.md#C-EDOR2). Add:

<a id="A04-EDOR1"></a>

#### A04-EDOR1

**Obligation:** A04-M1.

**Condition:** The product baseline is identifiable and accessible for planned checks; read/write Scope distinguishes product and test artifacts.

**VerificationMethod — joint:** Read identity and verify permitted boundaries.

**Expected Evidence:** Baseline and authority records.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A04-EDOR2"></a>

#### A04-EDOR2

**Obligation:** A04-R3.

**Condition:** Necessary runner dependencies and permissions for construction/execution are actually available or their authorized setup is part of this Contract.

**VerificationMethod — joint:** Confirm actual tools/prerequisites; creation of final test commands remains Work.

**Expected Evidence:** Capability observations; no assumed runner.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Execution.DoD

Inherit [C-EDOD1](../../../references/common-gates.en.md#C-EDOD1), [C-EDOD2](../../../references/common-gates.en.md#C-EDOD2). Add:

<a id="A04-EDOD1"></a>

#### A04-EDOD1

**Obligation:** A04-R1.

**Condition:** Each new Requirement is linked to a runnable check whose expected observation is semantically justified.

**VerificationMethod — joint:** Validate map completeness and review oracle independence.

**Expected Evidence:** V1 map and oracle grounds.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A04-EDOD2"></a>

#### A04-EDOD2

**Obligation:** A04-R2.

**Condition:** All prescribed new-behavior checks have meaningful RED observations on the unchanged baseline; unrelated faults are not counted.

**VerificationMethod — joint:** Execute concrete commands and classify each failure against its planned expectation.

**Expected Evidence:** V2 run output, environment and failure classification.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A04-EDOD3"></a>

#### A04-EDOD3

**Obligation:** A04-R3.

**Condition:** Commands and prerequisites are explicit and actually exercised for the delivered checks.

**VerificationMethod — mechanical:** Resolve runner/config and compare invocation with captured output.

**Expected Evidence:** V3 runner record and reproducible commands.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A04-EDOD4"></a>

#### A04-EDOD4

**Obligation:** A04-R4.

**Condition:** Product baseline is unchanged; test/fixture expectations and their identities are recorded for future comparison.

**VerificationMethod — joint:** Compare product revision/content and identify accepted check sources.

**Expected Evidence:** V4 product diff and verification-contract identity.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

## Verification and subject review criteria

| ID | Kind | Procedure | Binding |
|---|---|---|---|
| <a id="A04-V1"></a>**A04-V1** | joint | Check every new Requirement has a check and assess its oracle/observational discrimination. | the accepted RequirementsBaseline/the accepted SolutionDesign and test revision |
| <a id="A04-V2"></a>**A04-V2** | joint | Capture actual failures and compare their cause with absent required behavior. | Baseline + tests + fixtures + environment |
| <a id="A04-V3"></a>**A04-V3** | mechanical | Confirm actual invocation exercises the delivered checks under named prerequisites. | Runner/config/command and output |
| <a id="A04-V4"></a>**A04-V4** | joint | Confirm unchanged product and identifiable fixed expectations for GREEN. | Baseline diff and check-contract fingerprint |

**Subject questions for the assigned Reviewer:**

- Can each check detect the missing required behavior rather than just fail?

- Does the oracle come from the Goal/Requirement rather than implementation internals?

- Are working legacy behaviors outside the new RED set and preserved for candidate checks?

Inspection and CorrectionReview authority are defined only in twill-activity; this section supplies subject verification criteria.

## Result payload

<a id="A04-O1"></a>

### A04-O1 — RED verification bundle

Use the existing Twill Result record and attach this subject payload or equivalent real artifacts. These field names are packaging guidance, not a host schema:

| Field | Required meaning |
|---|---|
| `checks` | Check ID, Requirement IDs, input, expected observation, oracle source |
| `check_artifacts` | Test and fixture identities; actual storage refs |
| `invocations` | Concrete command, working context, prerequisites, selection |
| `red_observations` | Per-check outcome, expected failure reason, actual reason and run Evidence |
| `baseline_binding` | Product identity before/after tests; evidence of no feature change |
| `verification_contract` | Expectation set, immutable identifiers and downstream comparison method |

All payload claims point to actual artifacts/Evidence and their versions. A proposed output is not accepted. Use the [record mapping](../../../references/record-mapping.en.md) and [subject payload scaffold](../../../assets/subject-result.template.json); do not invent receipts.

## Subject branches and Evidence applicability

**Permitted unchanged/skip behavior:** No automatic skip for green-on-baseline behavior; no manufactured failing test.

**Other exceptions:** If intended new behavior is already fulfilled, record the discrepancy; this template grants no artificial RED or unilateral skip. Fixing a test/environment issue inside authorized Work is not acceptance Evidence until a valid subject check runs. Invalid frozen requirements use Twill's non-expanding route.

**When Evidence becomes inapplicable:** Changes in baseline, assertions/oracles, fixtures, runner selection or material environment invalidate affected RED claims. The verification contract records expectations separately from incidental implementation details.
