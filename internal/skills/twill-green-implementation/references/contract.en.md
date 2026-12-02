# GREEN implementation — subject Contract clauses

Definitions and processing rules are owned by [twill-activity](../../twill-activity/SKILL.md). These are the **subject-specific input/output conditions, work-method obligations and verification requirements**, not another WorkProtocol. Read the subject algorithm in [SKILL.md](../SKILL.md). A selected criterion is instantiated for this Task; its presence here is not evidence of fulfillment.

## Inputs

| Input | Producer/source | Needed by | Use |
|---|---|---|---|
| Accepted Requirements and design | the accepted RequirementsBaseline, the accepted SolutionDesign | Preparation | Define obligations and engineering solution. |
| Baseline and preservation facts | the current-state dossier | Preparation | Bound changes and legacy constraints. |
| Accepted RED bundle | the accepted RED verification bundle | Preparation | Define exact expected behavior, commands and meaningful starting failure. |

An incoming reference denotes a specific accepted revision where required. Stated assumptions are not observations. The calling composition identifies producers; external readiness is checked independently of earlier Acceptance.

## Result obligations

<a id="A05-R1"></a>

### A05-R1

The implementation provides all new required behavior within accepted Scope and rules.

**Observable output:** Source/change Result with Requirement links.

<a id="A05-R2"></a>

### A05-R2

The agreed task checks pass on the submitted ResultRevision with original expectations intact.

**Observable output:** GREEN run and unchanged-verification comparison.

<a id="A05-R3"></a>

### A05-R3

The user-observable Goal is directly demonstrated on that revision; affected existing behavior and states required to be preserved remain conforming. Known prohibited or unauthorized side effects do not remain in the submitted conforming Result. Material undetermined effects are explicitly unconfirmed, not passed. Use the shared decision classification DC07/DC08 before Submission.

**Observable output:** Goal example output and attributable effect review.

<a id="A05-R4"></a>

### A05-R4

The delivered source and supporting evidence can be continued by improvement assessment without re-deriving accepted design.

**Observable output:** Identified implementation record with applicable inputs and limitations.

## Method obligations

<a id="A05-M1"></a>

### A05-M1

Implement inside the accepted design/requirements; retain technical freedom only where obligations allow it.

<a id="A05-M2"></a>

### A05-M2

Do not remove assertions, alter expected values, disable checks or change a Requirement to obtain GREEN.

<a id="A05-M3"></a>

### A05-M3

Use contracted local checks and causal diagnosis; do not automatically perform full system/regression audits or optional improvements.

Method requirements constrain acquisition of a trustworthy Result. They do not authorize a preferred technology, a broader product goal, or extra mandatory work.

## Subject requirements for Preparation

1. Translate the accepted design into concrete implementation WorkSteps for the current change only. Do not redesign because another approach is fashionable.

2. Pin the check expectation identities and the task-scoped command selection; identify concrete affected boundaries and goal examples.

3. Define the ResultRevision and evidence mapping used at submission. Plan local implementation/debugging without creating extra review loops or new pass quotas.

These are subject-specific preparation requirements. Admission, plan agreement and phase transitions belong to twill-activity.

## Subject entry and exit conditions

### Preparation.DoR

Inherit [C-PDOR1](../../../references/common-gates.en.md#C-PDOR1), [C-PDOR2](../../../references/common-gates.en.md#C-PDOR2). Add:

<a id="A05-PDOR1"></a>

#### A05-PDOR1

**Obligation:** A05-R1.

**Condition:** the accepted RequirementsBaseline/the current-state dossier/the accepted SolutionDesign/the accepted RED verification bundle are accepted and applicable; RED evidence identifies actual missing behavior.

**VerificationMethod — joint:** Resolve refs and meaningful RED classification.

**Expected Evidence:** Accepted input bundle.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A05-PDOR2"></a>

#### A05-PDOR2

**Obligation:** A05-R2.

**Condition:** The prescribed task check commands and necessary development capabilities are known.

**VerificationMethod — mechanical:** Read actual runner instructions and scope.

**Expected Evidence:** Command/capability refs.

**Evaluator:** Harness or authorized mechanical checker.

### Preparation.DoD

Inherit [C-PDOD1](../../../references/common-gates.en.md#C-PDOD1), [C-PDOD2](../../../references/common-gates.en.md#C-PDOD2). Add:

<a id="A05-PDOD1"></a>

#### A05-PDOD1

**Obligation:** A05-R1,A05-R3.

**Condition:** The implementation plan covers each new Requirement and its known affected boundaries without redoing the accepted SolutionDesign.

**VerificationMethod — semantic:** Review WorkSteps against accepted design.

**Expected Evidence:** Proposed plan and impact scope.

**Evaluator:** Reviewer.

<a id="A05-PDOD2"></a>

#### A05-PDOD2

**Obligation:** A05-R2,A05-R4.

**Condition:** The plan binds original checks, target source identity and direct goal observations to the final submission.

**VerificationMethod — joint:** Inspect Evidence procedure and result fields.

**Expected Evidence:** Concrete execution criteria and identity plan.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Execution.DoR

Inherit [C-EDOR1](../../../references/common-gates.en.md#C-EDOR1), [C-EDOR2](../../../references/common-gates.en.md#C-EDOR2). Add:

<a id="A05-EDOR1"></a>

#### A05-EDOR1

**Obligation:** A05-M1.

**Condition:** Accepted design, frozen execution Contract and target baseline are actually available with authorized write scope.

**VerificationMethod — joint:** Read target identity and required inputs.

**Expected Evidence:** Identity/authority confirmation.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A05-EDOR2"></a>

#### A05-EDOR2

**Obligation:** A05-R2.

**Condition:** The agreed checks can run under identified prerequisites and their expectations match the accepted RED bundle.

**VerificationMethod — mechanical:** Compare check identity and runner readiness; GREEN itself is not required at entry.

**Expected Evidence:** Expectation comparison and runner prerequisite record.

**Evaluator:** Harness or authorized mechanical checker.

### Execution.DoD

Inherit [C-EDOD1](../../../references/common-gates.en.md#C-EDOD1), [C-EDOD2](../../../references/common-gates.en.md#C-EDOD2). Add:

<a id="A05-EDOD1"></a>

#### A05-EDOD1

**Obligation:** A05-R1.

**Condition:** The implementation supplies the required behavior without unauthorized extra functionality.

**VerificationMethod — semantic:** Review current diff against Requirements and design.

**Expected Evidence:** V1 implementation mapping and Scope judgment.

**Evaluator:** Reviewer.

<a id="A05-EDOD2"></a>

#### A05-EDOD2

**Obligation:** A05-R2.

**Condition:** All agreed task checks pass on the submitted version and expectations are unchanged.

**VerificationMethod — joint:** Run selected commands and compare oracle/assertion contract with the accepted RED verification bundle.

**Expected Evidence:** V2 actual GREEN output and check identity.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A05-EDOD3"></a>

#### A05-EDOD3

**Obligation:** A05-R3.

**Condition:** Goal examples produce the required observations on the submitted revision; applicable preserved behavior and affected state boundaries are confirmed. No confirmed prohibited or unauthorized side effect remains. Materially undetermined preservation does not satisfy this criterion; disclosure alone is not compliance. Apply DC07/DC08 and record the authorized disposition.

**VerificationMethod — joint:** Exercise user-facing examples and inspect affected code paths.

**Expected Evidence:** V3 direct Goal output and bounded semantic review.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A05-EDOD4"></a>

#### A05-EDOD4

**Obligation:** A05-R4.

**Condition:** A versioned implementation, Evidence and remaining limitations are ready for improvement assessment.

**VerificationMethod — mechanical:** Resolve output/input/Evidence refs on the same revision.

**Expected Evidence:** V4 implementation identity record.

**Evaluator:** Harness or authorized mechanical checker.

## Verification and subject review criteria

| ID | Kind | Procedure | Binding |
|---|---|---|---|
| <a id="A05-V1"></a>**A05-V1** | semantic | Map implementation changes to Requirements and assess Scope/known effects. | Current diff, the accepted RequirementsBaseline/the current-state dossier/the accepted SolutionDesign |
| <a id="A05-V2"></a>**A05-V2** | joint | Execute original agreed task checks and confirm fixed expectations. | Implementation + the accepted RED verification bundle check/fixture/runner identities |
| <a id="A05-V3"></a>**A05-V3** | joint | Observe required Goal through actual interface and review affected boundaries. | the accepted RequirementsBaseline examples and current ResultRevision |
| <a id="A05-V4"></a>**A05-V4** | mechanical | Resolve coherent source/input/Evidence identities for handoff. | Entire A05-O1 record |

**Subject questions for the assigned Reviewer:**

- Is GREEN produced by implementation changes rather than altered acceptance expectations?

- Does the actual interface achieve the Goal?

- Are disclosed effects bounded and justified, without turning a preference into new work?

Inspection and CorrectionReview authority are defined only in twill-activity; this section supplies subject verification criteria.

## Result payload

<a id="A05-O1"></a>

### A05-O1 — GREEN implementation record

Use the existing Twill Result record and attach this subject payload or equivalent real artifacts. These field names are packaging guidance, not a host schema:

| Field | Required meaning |
|---|---|
| `implementation` | Source/change revision and relevant object identities |
| `requirement_changes` | Requirement → design element → implemented behavior/change |
| `verification` | Actual commands, check identities, outcomes and expected-oracle comparison |
| `goal_observations` | Invocations/context and actual user-facing outputs |
| `effects` | Known touched boundaries, preservation assessment and explicit limits |
| `continuation` | Accepted design/input refs and usable current source for improvement assessment |

All payload claims point to actual artifacts/Evidence and their versions. A proposed output is not accepted. Use the [record mapping](../../../references/record-mapping.en.md) and [subject payload scaffold](../../../assets/subject-result.template.json); do not invent receipts.

## Subject branches and Evidence applicability

**Permitted unchanged/skip behavior:** No template-authorized content skip.

**Other exceptions:** A genuine defective frozen test contract is not permission to fix its expectations silently; report the exact conflict under Twill. Internal implementation diagnosis is not an extra Reviewer round and is not claimed to have a fixed runtime. After Submission only authorized operations may change the result.

**When Evidence becomes inapplicable:** Relevant source changes invalidate affected GREEN/Goal observations. A changed test expectation invalidates equivalence to the accepted RED verification bundle even if the new run passes.
