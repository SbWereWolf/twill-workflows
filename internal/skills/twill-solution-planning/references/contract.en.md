# Solution planning — subject Contract clauses

Definitions and processing rules are owned by [twill-activity](../../twill-activity/SKILL.md). These are the **subject-specific input/output conditions, work-method obligations and verification requirements**, not another WorkProtocol. Read the subject algorithm in [SKILL.md](../SKILL.md). A selected criterion is instantiated for this Task; its presence here is not evidence of fulfillment.

## Inputs

| Input | Producer/source | Needed by | Use |
|---|---|---|---|
| Accepted requirements | the accepted RequirementsBaseline | Preparation | Required properties and GoalConditions. |
| Accepted current-state dossier | the current-state dossier | Preparation | Baseline, gaps, preserved behavior and limits. |
| Existing mandatory engineering rules | Task context | Preparation | Only applicable rules; reviewer preferences are not mandatory. |

An incoming reference denotes a specific accepted revision where required. Stated assumptions are not observations. The calling composition identifies producers; external readiness is checked independently of earlier Acceptance.

## Result obligations

<a id="A03-R1"></a>

### A03-R1

Every new Requirement is served by a concrete design element and observable behavior.

**Observable output:** Requirement-to-design map.

<a id="A03-R2"></a>

### A03-R2

The design identifies affected interfaces, responsibilities, data/state and algorithms with implementable detail appropriate to the change.

**Observable output:** Engineering design, not just a work checklist.

<a id="A03-R3"></a>

### A03-R3

Preserved boundaries, known side-effect risks and necessary dependencies are explicitly handled.

**Observable output:** Boundary/impact decisions tied to AS-IS.

<a id="A03-R4"></a>

### A03-R4

Verification intentions and feasibility grounds are sufficient for RED development and implementation, with assumptions explicit.

**Observable output:** Goal examples, seams, decision rationale and material limits.

## Method obligations

<a id="A03-M1"></a>

### A03-M1

Derive decisions from accepted Requirements and facts. Do not reopen those baselines or compare unrelated alternatives indefinitely.

<a id="A03-M2"></a>

### A03-M2

Retain implementation freedom where obligations do not constrain it. A Reviewer preference is a DeferredProposal unless an existing obligation is violated.

<a id="A03-M3"></a>

### A03-M3

Do not equate a design diagram or plan length with demonstrated feasibility; distinguish justified design from executed proof.

Method requirements constrain acquisition of a trustworthy Result. They do not authorize a preferred technology, a broader product goal, or extra mandatory work.

## Subject requirements for Preparation

1. List the engineering decisions needed to close the documented gaps, not the decisions already made in universal Preparation.

2. Define the expected SolutionDesign fields and how feasibility and Goal sufficiency will be assessed. Identify any essential unavailable evidence.

3. Plan only production of this design. The design may specify future interfaces and verification intentions without pretending future code or tests exist.

These are subject-specific preparation requirements. Admission, plan agreement and phase transitions belong to twill-activity.

## Subject entry and exit conditions

### Preparation.DoR

Inherit [C-PDOR1](../../../references/common-gates.en.md#C-PDOR1), [C-PDOR2](../../../references/common-gates.en.md#C-PDOR2). Add:

<a id="A03-PDOR1"></a>

#### A03-PDOR1

**Obligation:** A03-R1.

**Condition:** the accepted RequirementsBaseline and the current-state dossier are accepted, identifiable and applicable.

**VerificationMethod — mechanical:** Resolve their revisions and recorded decisions.

**Expected Evidence:** Input refs.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A03-PDOR2"></a>

#### A03-PDOR2

**Obligation:** A03-R4.

**Condition:** Known AS-IS uncertainties can be classified with respect to the required design decisions.

**VerificationMethod — semantic:** Inspect unresolved conditions and decision needs.

**Expected Evidence:** Design-input sufficiency assessment.

**Evaluator:** Reviewer.

### Preparation.DoD

Inherit [C-PDOD1](../../../references/common-gates.en.md#C-PDOD1), [C-PDOD2](../../../references/common-gates.en.md#C-PDOD2). Add:

<a id="A03-PDOD1"></a>

#### A03-PDOD1

**Obligation:** A03-R2.

**Condition:** The plan will produce engineering decisions, not duplicate the Activity ExecutionPlan.

**VerificationMethod — semantic:** Compare planned outputs with actual interfaces/data/behavior needs.

**Expected Evidence:** Preparation plan and review.

**Evaluator:** Reviewer.

<a id="A03-PDOD2"></a>

#### A03-PDOD2

**Obligation:** A03-R1,A03-R3,A03-R4.

**Condition:** The plan covers requirement traceability, preservation, feasibility and verification intentions without fabricating future tests.

**VerificationMethod — joint:** Inspect output fields, WorkSteps and planned checks.

**Expected Evidence:** Concrete DoR/DoD and VerificationMethods.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Execution.DoR

Inherit [C-EDOR1](../../../references/common-gates.en.md#C-EDOR1), [C-EDOR2](../../../references/common-gates.en.md#C-EDOR2). Add:

<a id="A03-EDOR1"></a>

#### A03-EDOR1

**Obligation:** A03-M1.

**Condition:** Accepted TO-BE/AS-IS and applicable rules are readable at specified versions.

**VerificationMethod — mechanical:** Resolve refs and rule scope.

**Expected Evidence:** Identity/readback records.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A03-EDOR2"></a>

#### A03-EDOR2

**Obligation:** A03-R4.

**Condition:** Essential feasibility inputs are available or explicitly support the admitted conditional design; no essential contradiction is silently unresolved.

**VerificationMethod — semantic:** Assess conditions against each design decision.

**Expected Evidence:** Applicable assumption/decision records.

**Evaluator:** Reviewer.

### Execution.DoD

Inherit [C-EDOD1](../../../references/common-gates.en.md#C-EDOD1), [C-EDOD2](../../../references/common-gates.en.md#C-EDOD2). Add:

<a id="A03-EDOD1"></a>

#### A03-EDOD1

**Obligation:** A03-R1.

**Condition:** Each Requirement maps to a decision and expected behavior; the set supports the Goal.

**VerificationMethod — joint:** Check mapping completeness and semantic sufficiency.

**Expected Evidence:** V1 design trace.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A03-EDOD2"></a>

#### A03-EDOD2

**Obligation:** A03-R2.

**Condition:** Necessary interface/state/algorithm decisions are specified enough to implement and verify, without relying on nonexistent artifacts.

**VerificationMethod — semantic:** Walk through representative inputs, errors and outputs under AS-IS.

**Expected Evidence:** V2 design walkthrough.

**Evaluator:** Reviewer.

<a id="A03-EDOD3"></a>

#### A03-EDOD3

**Obligation:** A03-R3.

**Condition:** The design includes justified effects and preservation of known boundaries without unrelated work.

**VerificationMethod — semantic:** Compare affected boundaries to AS-IS and Scope.

**Expected Evidence:** V3 impact review.

**Evaluator:** Reviewer.

<a id="A03-EDOD4"></a>

#### A03-EDOD4

**Obligation:** A03-R4.

**Condition:** RED can derive checks and GREEN can implement from the design; feasibility and uncertainty are accurately qualified.

**VerificationMethod — semantic:** Follow each required behavior to a verification seam and feasible means.

**Expected Evidence:** V4 feasibility and verification-intention judgment.

**Evaluator:** Reviewer.

## Verification and subject review criteria

| ID | Kind | Procedure | Binding |
|---|---|---|---|
| <a id="A03-V1"></a>**A03-V1** | joint | Check complete Requirement mapping and Goal sufficiency. | the accepted RequirementsBaseline and SolutionDesign revision |
| <a id="A03-V2"></a>**A03-V2** | semantic | Walk actual designed behavior with accepted examples and known constraints. | Design and AS-IS inputs |
| <a id="A03-V3"></a>**A03-V3** | semantic | Assess necessary changes and preservation at affected boundaries. | Design impact map and Task Scope |
| <a id="A03-V4"></a>**A03-V4** | semantic | Assess feasibility and ability to derive independent observation/oracle checks. | Design, conditions and planned verification seams |

**Subject questions for the assigned Reviewer:**

- Does the design describe a solution, not merely steps to later discover a solution?

- Do design decisions cover the Goal without changing requirements?

- Are alternatives judged by existing obligations rather than Reviewer taste?

Inspection and CorrectionReview authority are defined only in twill-activity; this section supplies subject verification criteria.

## Result payload

<a id="A03-O1"></a>

### A03-O1 — Engineering SolutionDesign

Use the existing Twill Result record and attach this subject payload or equivalent real artifacts. These field names are packaging guidance, not a host schema:

| Field | Required meaning |
|---|---|
| `design_elements` | Decision ID, responsibility, Requirement refs, grounds |
| `interfaces_and_state` | Input/output/error/state contracts needed for the change |
| `mechanisms` | Algorithms, components and dependency use with qualified feasibility |
| `impact_map` | Affected boundaries, justified effects and preservation obligations |
| `verification_intentions` | Requirement, observation seam, expected outcome and oracle basis |
| `identity_and_limits` | Input revisions, subject ResultRevision, unresolved conditions and scope exclusions |

All payload claims point to actual artifacts/Evidence and their versions. A proposed output is not accepted. Use the [record mapping](../../../references/record-mapping.en.md) and [subject payload scaffold](../../../assets/subject-result.template.json); do not invent receipts.

## Subject branches and Evidence applicability

**Permitted unchanged/skip behavior:** No template-authorized content skip.

**Other exceptions:** A design that needs a new capability or premise outside the admitted Contract does not authorize changing the Task. Record the exact unestablished condition. Future agent preferences do not reopen an accepted design.

**When Evidence becomes inapplicable:** Changes in Requirements, AS-IS boundaries or selected design behavior invalidate the affected mapping/feasibility judgments. No silent rebaselining of earlier accepted obligations.
