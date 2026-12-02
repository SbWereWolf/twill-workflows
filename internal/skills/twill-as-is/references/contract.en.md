# Current-state analysis — subject Contract clauses

Definitions and processing rules are owned by [twill-activity](../../twill-activity/SKILL.md). These are the **subject-specific input/output conditions, work-method obligations and verification requirements**, not another WorkProtocol. Read the subject algorithm in [SKILL.md](../SKILL.md). A selected criterion is instantiated for this Task; its presence here is not evidence of fulfillment.

## Inputs

| Input | Producer/source | Needed by | Use |
|---|---|---|---|
| Accepted requirements packet | the accepted RequirementsBaseline | Preparation | Defines what must be investigated and why. |
| Existing source/runtime/interface locations | Task assignment and authorized project access | Preparation | Locations/access can be known before facts are investigated. |
| Task starting revision and existing change boundaries | Task context; identify during observation if not already fixed | Execution | Record a concrete baseline without inventing an empty repository. |

An incoming reference denotes a specific accepted revision where required. Stated assumptions are not observations. The calling composition identifies producers; external readiness is checked independently of earlier Acceptance.

## Result obligations

<a id="A02-R1"></a>

### A02-R1

Relevant existing behavior and constraints are supported by exact sources or actual observations.

**Observable output:** Fact records with provenance and limits.

<a id="A02-R2"></a>

### A02-R2

A stable initial product identity and preserved-behavior constraints are recorded.

**Observable output:** Baseline identity and characterization evidence where applicable.

<a id="A02-R3"></a>

### A02-R3

Each new Requirement has a gap assessment and each relevant GoalCondition has a checked status or explicit unknown.

**Observable output:** Requirement-gap/condition map.

<a id="A02-R4"></a>

### A02-R4

The dossier is sufficient for solution-design work and makes material unknowns and contradictions visible.

**Observable output:** Decision-ready bounded AS-IS dossier, not an asserted full audit.

## Method obligations

<a id="A02-M1"></a>

### A02-M1

Scope observation by accepted TO-BE; do not quietly modify frozen requirements or premise meanings.

<a id="A02-M2"></a>

### A02-M2

Use actual source or runtime evidence and permitted observation capabilities; mark static inference separately from executed behavior.

<a id="A02-M3"></a>

### A02-M3

Do not change product behavior during discovery or introduce legacy requirements to force RED; unauthorized diagnostics are not allowed.

Method requirements constrain acquisition of a trustworthy Result. They do not authorize a preferred technology, a broader product goal, or extra mandatory work.

## Subject requirements for Preparation

1. Map each Requirement and material GoalCondition to the smallest source or observation needed; name the boundaries that do not require investigation.

2. Choose read-only or explicitly authorized diagnostic procedures and the means to distinguish facts from inference; do not require completed discovery for its own DoR.

3. Plan baseline identification, compatibility observations and the report of contradicted assumptions. Leave engineering solution decisions to solution-design work.

These are subject-specific preparation requirements. Admission, plan agreement and phase transitions belong to twill-activity.

## Subject entry and exit conditions

### Preparation.DoR

Inherit [C-PDOR1](../../../references/common-gates.en.md#C-PDOR1), [C-PDOR2](../../../references/common-gates.en.md#C-PDOR2). Add:

<a id="A02-PDOR1"></a>

#### A02-PDOR1

**Obligation:** A02-M1.

**Condition:** Accepted the accepted RequirementsBaseline and its baseline decision are available; the investigation target is named.

**VerificationMethod — joint:** Resolve TO-BE and target references.

**Expected Evidence:** Accepted input/assignment refs.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A02-PDOR2"></a>

#### A02-PDOR2

**Obligation:** A02-M2.

**Condition:** Potential observation sources and requested access scope can be identified without assuming observation results.

**VerificationMethod — semantic:** Assess whether the planned investigation has authorized means.

**Expected Evidence:** Source/access map with unresolved permissions.

**Evaluator:** Reviewer.

### Preparation.DoD

Inherit [C-PDOD1](../../../references/common-gates.en.md#C-PDOD1), [C-PDOD2](../../../references/common-gates.en.md#C-PDOD2). Add:

<a id="A02-PDOD1"></a>

#### A02-PDOD1

**Obligation:** A02-R1,A02-R3.

**Condition:** The plan links each necessary observation to a Requirement or material GoalCondition, and states how it will become Evidence.

**VerificationMethod — joint:** Inspect observation-to-obligation mapping.

**Expected Evidence:** Proposed observation plan.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A02-PDOD2"></a>

#### A02-PDOD2

**Obligation:** A02-R2,A02-R4.

**Condition:** Baseline identity, fact/inference classification and contradiction handling are planned without adding an implementation task.

**VerificationMethod — semantic:** Inspect output format and boundary of diagnosis.

**Expected Evidence:** Reviewed ExecutionPlan and Scope.

**Evaluator:** Reviewer.

### Execution.DoR

Inherit [C-EDOR1](../../../references/common-gates.en.md#C-EDOR1), [C-EDOR2](../../../references/common-gates.en.md#C-EDOR2). Add:

<a id="A02-EDOR1"></a>

#### A02-EDOR1

**Obligation:** A02-M2.

**Condition:** The specified sources/targets can actually be read or observed under recorded authority.

**VerificationMethod — joint:** Check actual capability/read access for planned observation.

**Expected Evidence:** Access evidence and limits; unavailable is not absent.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A02-EDOR2"></a>

#### A02-EDOR2

**Obligation:** A02-M1.

**Condition:** The accepted TO-BE revision and observation programme are available at execution time.

**VerificationMethod — mechanical:** Resolve refs and frozen contract.

**Expected Evidence:** Input identity checks.

**Evaluator:** Harness or authorized mechanical checker.

### Execution.DoD

Inherit [C-EDOD1](../../../references/common-gates.en.md#C-EDOD1), [C-EDOD2](../../../references/common-gates.en.md#C-EDOD2). Add:

<a id="A02-EDOD1"></a>

#### A02-EDOD1

**Obligation:** A02-R1.

**Condition:** All asserted relevant facts have provenance; static and runtime conclusions are distinguished.

**VerificationMethod — joint:** Read source locations and diagnostic records; inspect inference wording.

**Expected Evidence:** V1 fact audit.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A02-EDOD2"></a>

#### A02-EDOD2

**Obligation:** A02-R2.

**Condition:** The initial product revision and applicable preservation constraints are explicit and reproducibly identifiable.

**VerificationMethod — joint:** Inspect identity and characterization observations.

**Expected Evidence:** V2 baseline dossier.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A02-EDOD3"></a>

#### A02-EDOD3

**Obligation:** A02-R3.

**Condition:** New Requirements and material GoalConditions have supported status; a contradicted accepted premise is not silently rewritten.

**VerificationMethod — joint:** Cross-check IDs, observations and original conditions.

**Expected Evidence:** V3 gap/condition map.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A02-EDOD4"></a>

#### A02-EDOD4

**Obligation:** A02-R4.

**Condition:** The next solution design can rely on the disclosed facts; known essential unknowns are not hidden as certainty.

**VerificationMethod — semantic:** Assess sufficiency for solution-design work using the planned decisions, not a full system audit.

**Expected Evidence:** V4 bounded-sufficiency judgment.

**Evaluator:** Reviewer.

## Verification and subject review criteria

| ID | Kind | Procedure | Binding |
|---|---|---|---|
| <a id="A02-V1"></a>**A02-V1** | joint | Resolve asserted fact sources and distinguish executed observations from static inference. | Source paths/lines and runtime revision |
| <a id="A02-V2"></a>**A02-V2** | joint | Check baseline identity and preservation observations. | Task starting product/environment |
| <a id="A02-V3"></a>**A02-V3** | joint | Map each Requirement and material condition to actual observation and gap. | the accepted RequirementsBaseline plus current facts |
| <a id="A02-V4"></a>**A02-V4** | semantic | Judge whether disclosed inputs suffice for the planned engineering decisions. | Entire bounded AS-IS dossier |

**Subject questions for the assigned Reviewer:**

- Are runtime claims actually executed and tied to the right revision?

- Did the investigation stay tied to TO-BE rather than becoming a general audit?

- Can solution-design work distinguish fact, inference and unresolved condition?

Inspection and CorrectionReview authority are defined only in twill-activity; this section supplies subject verification criteria.

## Result payload

<a id="A02-O1"></a>

### A02-O1 — Current-state dossier

Use the existing Twill Result record and attach this subject payload or equivalent real artifacts. These field names are packaging guidance, not a host schema:

| Field | Required meaning |
|---|---|
| `baseline` | Source/config/runtime identifiers and initial Task product revision |
| `facts` | Assertion, source or observation, context, confidence/limits without invented measurements |
| `gaps` | Requirement ID, observed state, missing behavior, supporting Evidence |
| `preservation` | Existing behavior/constraints not part of the new RED obligation set |
| `conditions` | Original GoalCondition ID, observed status, contradiction/unknown and consequence |
| `design_inputs` | Relevant boundaries and decisions supported; exact essential unknowns |

All payload claims point to actual artifacts/Evidence and their versions. A proposed output is not accepted. Use the [record mapping](../../../references/record-mapping.en.md) and [subject payload scaffold](../../../assets/subject-result.template.json); do not invent receipts.

## Subject branches and Evidence applicability

**Permitted unchanged/skip behavior:** No template-authorized content skip.

**Other exceptions:** When a supposedly new Requirement is already fulfilled, record the discrepancy. Do not fabricate RED, silently remove the frozen Requirement or invent skip permission for verification-development work. A contradicted essential premise uses the existing deficiency/NonAcceptance route; no automatic new Task.

**When Evidence becomes inapplicable:** A changed observed source/runtime/config invalidates affected facts and gap conclusions. A change in relevant access does not prove observations of the inaccessible system.
