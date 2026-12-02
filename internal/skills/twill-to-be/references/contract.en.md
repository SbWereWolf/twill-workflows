# Intent and requirements analysis — subject Contract clauses

Definitions and processing rules are owned by [twill-activity](../../twill-activity/SKILL.md). These are the **subject-specific input/output conditions, work-method obligations and verification requirements**, not another WorkProtocol. Read the subject algorithm in [SKILL.md](../SKILL.md). A selected criterion is instantiated for this Task; its presence here is not evidence of fulfillment.

## Inputs

| Input | Producer/source | Needed by | Use |
|---|---|---|---|
| Task Goal and Scope | Customer assignment | Preparation | Identify the desired change and authorized boundary. |
| Intent and stated conditions | Customer statements or already authorized source records | Preparation | Retain source and confirmation status; stated is not observed. |
| Existing mandatory constraints, if supplied | Task Contract / applicable rules | Preparation | Distinguish constraints from new product functionality. |

An incoming reference denotes a specific accepted revision where required. Stated assumptions are not observations. The calling composition identifies producers; external readiness is checked independently of earlier Acceptance.

## Result obligations

<a id="A01-R1"></a>

### A01-R1

New Requirements are individually identifiable, testable, noncontradictory, and attributable to the Task Goal.

**Observable output:** Requirement records with obligation, observable fulfillment and source.

<a id="A01-R2"></a>

### A01-R2

GoalConditions have sources and status; conditional sufficiency never masquerades as unconditional feasibility or Customer agreement.

**Observable output:** Condition records distinguishing stated, observed, unresolved and contradicted facts.

<a id="A01-R3"></a>

### A01-R3

Each Requirement has a necessity rationale, and the whole set has an explicit sufficiency argument against the Goal.

**Observable output:** Goal-to-Requirement matrix and counterexamples considered within Scope.

<a id="A01-R4"></a>

### A01-R4

The Result is suitable as a RequirementsBaseline with concrete goal examples and separate compatibility constraints.

**Observable output:** Versioned requirements packet; baseline acceptance is requested through Twill, not invented.

## Method obligations

<a id="A01-M1"></a>

### A01-M1

Derive TO-BE from Intent before AS-IS. Do not reshape the Goal to match a guessed implementation.

<a id="A01-M2"></a>

### A01-M2

Keep necessary implementation choices out of Requirement wording unless the Customer or an existing rule actually requires them.

<a id="A01-M3"></a>

### A01-M3

Distinguish a proposed interpretation, an explicit Customer decision, and Reviewer semantic judgment. Do not silently dispose of an essential unknown.

Method requirements constrain acquisition of a trustworthy Result. They do not authorize a preferred technology, a broader product goal, or extra mandatory work.

## Subject requirements for Preparation

1. Identify the sources of Intent and the permitted interpretation scope; list material decisions that need actual Customer evidence rather than assumption.

2. Plan requirement derivation and sufficiency assessment. Define the format of Requirement IDs, GoalConditions and examples; do not author the requirements as a prerequisite to planning.

3. Instantiate the Execution gates below and specify which unknowns are acceptable explicitly conditional premises versus unresolved conditions preventing a valid sufficiency conclusion.

These are subject-specific preparation requirements. Admission, plan agreement and phase transitions belong to twill-activity.

## Subject entry and exit conditions

### Preparation.DoR

Inherit [C-PDOR1](../../../references/common-gates.en.md#C-PDOR1), [C-PDOR2](../../../references/common-gates.en.md#C-PDOR2). Add:

<a id="A01-PDOR1"></a>

#### A01-PDOR1

**Obligation:** Task Goal.

**Condition:** Intent, Goal, Scope and their source records are accessible; no accepted product requirements or AS-IS result is required.

**VerificationMethod — joint:** Resolve assignment links and compare the stated Goal with Intent.

**Expected Evidence:** Source refs and applicable assignment.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A01-PDOR2"></a>

#### A01-PDOR2

**Obligation:** Task GoalConditions.

**Condition:** Material stated conditions can be identified, including explicit unknowns; a decision requiring Customer authority is not invented.

**VerificationMethod — semantic:** Classify supplied conditions and ownership of unresolved meaning.

**Expected Evidence:** Input condition/decision list.

**Evaluator:** Reviewer.

### Preparation.DoD

Inherit [C-PDOD1](../../../references/common-gates.en.md#C-PDOD1), [C-PDOD2](../../../references/common-gates.en.md#C-PDOD2). Add:

<a id="A01-PDOD1"></a>

#### A01-PDOD1

**Obligation:** A01-R1,A01-R3.

**Condition:** The derivation plan defines how to obtain individual and collective requirement justification.

**VerificationMethod — semantic:** Review proposed WorkSteps and output fields against the Goal.

**Expected Evidence:** Proposed ExecutionPlan and attributed review.

**Evaluator:** Reviewer.

<a id="A01-PDOD2"></a>

#### A01-PDOD2

**Obligation:** A01-R2,A01-R4.

**Condition:** The plan includes premise status, goal examples, frozen-baseline identity and no fictional environment confirmation.

**VerificationMethod — joint:** Inspect planned records and their Evidence sources.

**Expected Evidence:** Plan criteria and condition-handling procedure.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Execution.DoR

Inherit [C-EDOR1](../../../references/common-gates.en.md#C-EDOR1), [C-EDOR2](../../../references/common-gates.en.md#C-EDOR2). Add:

<a id="A01-EDOR1"></a>

#### A01-EDOR1

**Obligation:** A01-M1.

**Condition:** The original Intent, Goal and stated GoalConditions remain available at the planned revisions.

**VerificationMethod — mechanical:** Read and identify specified source records.

**Expected Evidence:** Readback/identity records.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A01-EDOR2"></a>

#### A01-EDOR2

**Obligation:** A01-M3.

**Condition:** Essential interpretive decisions needed for this analysis are supplied by an authorized source, or an explicitly permitted conditional analysis is stated.

**VerificationMethod — semantic:** Compare unresolved conditions to the admitted Contract.

**Expected Evidence:** Decision refs or recorded conditional scope; no guessed assent.

**Evaluator:** Reviewer.

### Execution.DoD

Inherit [C-EDOD1](../../../references/common-gates.en.md#C-EDOD1), [C-EDOD2](../../../references/common-gates.en.md#C-EDOD2). Add:

<a id="A01-EDOD1"></a>

#### A01-EDOD1

**Obligation:** A01-R1.

**Condition:** Every proposed new Requirement has an ID, source and observable fulfillment condition; no unresolved internal contradiction is hidden.

**VerificationMethod — joint:** Check record completeness; Reviewer tests requirement meaning with examples.

**Expected Evidence:** V1 requirement audit and semantic judgment.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A01-EDOD2"></a>

#### A01-EDOD2

**Obligation:** A01-R2.

**Condition:** Every material sufficiency premise is explicitly sourced and qualified.

**VerificationMethod — joint:** Compare condition fields with actual supplied statements/observations.

**Expected Evidence:** V2 condition audit.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A01-EDOD3"></a>

#### A01-EDOD3

**Obligation:** A01-R3.

**Condition:** Necessity and set-level sufficiency are established for the stated Goal within the declared conditions.

**VerificationMethod — semantic:** Evaluate Goal examples and potential within-Scope counterexamples; record the grounds and limitations.

**Expected Evidence:** V3 attributable sufficiency judgment.

**Evaluator:** Reviewer.

<a id="A01-EDOD4"></a>

#### A01-EDOD4

**Obligation:** A01-R4.

**Condition:** Requirements packet is versioned, usable by AS-IS, and includes new behavior, compatibility constraints and goal examples without falsely asserting baseline acceptance.

**VerificationMethod — joint:** Resolve packet references and inspect the distinction between change and preservation.

**Expected Evidence:** V4 packet identity, examples and requested baseline decision.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

## Verification and subject review criteria

| ID | Kind | Procedure | Binding |
|---|---|---|---|
| <a id="A01-V1"></a>**A01-V1** | joint | Check IDs, links and fulfillment descriptions; inspect consistency and actual necessity. | Requirement records and Goal revision |
| <a id="A01-V2"></a>**A01-V2** | joint | Audit condition sources and statuses; unknown is not observed. | GoalConditions and source revisions |
| <a id="A01-V3"></a>**A01-V3** | semantic | Evaluate necessary properties and collective sufficiency against the original Goal, with conditional grounds. | Requirements set, Goal, conditions, examples |
| <a id="A01-V4"></a>**A01-V4** | joint | Verify packet identity, distinctions and goal-example oracles. | A01-O1 revision and referred inputs |

**Subject questions for the assigned Reviewer:**

- Is the set sufficient for the Goal rather than merely well formatted?

- Is any implementation preference masquerading as a Customer Requirement?

- Are environmental assumptions or demonstration choices explicitly qualified?

Inspection and CorrectionReview authority are defined only in twill-activity; this section supplies subject verification criteria.

## Result payload

<a id="A01-O1"></a>

### A01-O1 — Requirements packet

Use the existing Twill Result record and attach this subject payload or equivalent real artifacts. These field names are packaging guidance, not a host schema:

| Field | Required meaning |
|---|---|
| `requirements` | Requirement ID, property, fulfillment observation, source, applicable conditions |
| `goal_conditions` | Condition ID, statement, source, status, consequence if false |
| `goal_trace` | Goal component → Requirement IDs → expected outcome; necessity and sufficiency grounds |
| `goal_examples` | Input/context, required observation, counterexample, oracle source |
| `compatibility_constraints` | Existing obligations to preserve; stated vs observed status |
| `limits_and_identity` | Unresolved conditions, Scope exclusions, ResultRevision and baseline decision refs |

All payload claims point to actual artifacts/Evidence and their versions. A proposed output is not accepted. Use the [record mapping](../../../references/record-mapping.en.md) and [subject payload scaffold](../../../assets/subject-result.template.json); do not invent receipts.

## Subject branches and Evidence applicability

**Permitted unchanged/skip behavior:** No template-authorized content skip. An approved empty requirement list is not inferred from missing analysis.

**Other exceptions:** A01 cannot invent Customer approval. A materially unsupported interpretation prevents the applicable gate; an admitted conditional analysis remains visibly conditional. A01 never obtains Admission by demanding that AS-IS already exists.

**When Evidence becomes inapplicable:** A changed Goal, condition meaning, requirement expectation or authorized interpretation invalidates the corresponding sufficiency Evidence; do not silently issue a replacement baseline.
