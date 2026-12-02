# Adoption into use — subject Contract clauses

Definitions and processing rules are owned by [twill-activity](../../twill-activity/SKILL.md). These are the **subject-specific input/output conditions, work-method obligations and verification requirements**, not another WorkProtocol. Read the subject algorithm in [SKILL.md](../SKILL.md). A selected criterion is instantiated for this Task; its presence here is not evidence of fulfillment.

## Inputs

| Input | Producer/source | Needed by | Use |
|---|---|---|---|
| Accepted published release | the identified published release | Preparation | Retrieval identity and application information. |
| Goal, conditions, documentation and candidate limits | the accepted RequirementsBaseline, the documentation result, the accepted release candidate | Preparation | Define what meaningful use must demonstrate. |
| Target environment and authority | Customer/Task environment | Preparation then actual check | Actual environment and entry points must be specified; no implicit production consent. |

An incoming reference denotes a specific accepted revision where required. Stated assumptions are not observations. The calling composition identifies producers; external readiness is checked independently of earlier Acceptance.

## Result obligations

<a id="A10-R1"></a>

### A10-R1

The intended release is applied/activated in the authorized target and its effective version is observed.

**Observable output:** Actual installation/activation and target identity.

<a id="A10-R2"></a>

### A10-R2

The user/operational entry point uses that version rather than a stale executable, route or service.

**Observable output:** Entry-point-to-version observation.

<a id="A10-R3"></a>

### A10-R3

The Task Goal is demonstrated in target conditions using the intended interaction and agreed acceptance observations.

**Observable output:** Actual use Evidence, not only package availability.

<a id="A10-R4"></a>

### A10-R4

The final Result records target, version, use, relevant limits and handoff including deferred proposals, without inventing Customer acceptance.

**Observable output:** Adoption record and original Goal linkage.

## Method obligations

<a id="A10-M1"></a>

### A10-M1

Use explicit target authority and actual application capabilities; secrets, environments and Customer decisions are not guessed.

<a id="A10-M2"></a>

### A10-M2

Resolve uncertain earlier effects before repeat; use only the supplied safe continuation. Do not assume every external action is reversible.

<a id="A10-M3"></a>

### A10-M3

Verify actual use through the consumer path outside development assumptions. Do not substitute a test checkout, upload receipt or documentation for deployment/use.

Method requirements constrain acquisition of a trustworthy Result. They do not authorize a preferred technology, a broader product goal, or extra mandatory work.

## Subject requirements for Preparation

1. Identify target use, runtime entry points and the allowed application/activation method; distinguish a local demonstration from the intended real target.

2. Specify version observation, applicable configuration/data conditions and a Goal example exercised through the consumer path, not only a source checkout.

3. Plan checks appropriate to target use and permitted handling of partial effects. Do not promise unavailable reversal or make a blanket full-regression requirement; use the admitted checks.

These are subject-specific preparation requirements. Admission, plan agreement and phase transitions belong to twill-activity.

## Subject entry and exit conditions

### Preparation.DoR

Inherit [C-PDOR1](../../../references/common-gates.en.md#C-PDOR1), [C-PDOR2](../../../references/common-gates.en.md#C-PDOR2). Add:

<a id="A10-PDOR1"></a>

#### A10-PDOR1

**Obligation:** A10-R1.

**Condition:** Published Result and its identity/application refs are available.

**VerificationMethod — mechanical:** Resolve the identified published release and upstream candidate metadata.

**Expected Evidence:** Published release refs.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A10-PDOR2"></a>

#### A10-PDOR2

**Obligation:** A10-R3.

**Condition:** Target, intended users/operations, relevant GoalConditions and observation authority are identified enough to plan.

**VerificationMethod — joint:** Inspect Task decisions and target specification.

**Expected Evidence:** Target/use plan inputs.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Preparation.DoD

Inherit [C-PDOD1](../../../references/common-gates.en.md#C-PDOD1), [C-PDOD2](../../../references/common-gates.en.md#C-PDOD2). Add:

<a id="A10-PDOD1"></a>

#### A10-PDOD1

**Obligation:** A10-R1,A10-R2.

**Condition:** Plan names the target application method and how effective entry-point version will be observed.

**VerificationMethod — joint:** Review real capability/method and version verification.

**Expected Evidence:** Concrete plan and DoR.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A10-PDOD2"></a>

#### A10-PDOD2

**Obligation:** A10-R3,A10-R4.

**Condition:** Plan defines Goal demonstration in target conditions, appropriate checks, evidence limits and final handoff without guaranteeing unsupported recovery.

**VerificationMethod — semantic:** Inspect observations and effect boundaries.

**Expected Evidence:** Reviewed DoD and methods.

**Evaluator:** Reviewer.

### Execution.DoR

Inherit [C-EDOR1](../../../references/common-gates.en.md#C-EDOR1), [C-EDOR2](../../../references/common-gates.en.md#C-EDOR2). Add:

<a id="A10-EDOR1"></a>

#### A10-EDOR1

**Obligation:** A10-M1.

**Condition:** The target is accessible under actual authorization and required application/configuration inputs are present.

**VerificationMethod — joint:** Observe target/access and required inputs; adopted state itself is not required yet.

**Expected Evidence:** Target readiness Evidence.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A10-EDOR2"></a>

#### A10-EDOR2

**Obligation:** A10-M2.

**Condition:** The release is the accepted published version; previous uncertain application effects are resolved before repetition.

**VerificationMethod — joint:** Verify retrieval identity and inspect existing target state.

**Expected Evidence:** Release/target observation.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Execution.DoD

Inherit [C-EDOD1](../../../references/common-gates.en.md#C-EDOD1), [C-EDOD2](../../../references/common-gates.en.md#C-EDOD2). Add:

<a id="A10-EDOD1"></a>

#### A10-EDOD1

**Obligation:** A10-R1.

**Condition:** The intended version is actually applied/activated at the agreed target.

**VerificationMethod — joint:** Observe effective deployment/version after authorized application.

**Expected Evidence:** V1 target identity and application Evidence.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A10-EDOD2"></a>

#### A10-EDOD2

**Obligation:** A10-R2.

**Condition:** The intended consumer entry point resolves to the observed new version.

**VerificationMethod — mechanical:** Resolve path/route/service and obtain effective version observation.

**Expected Evidence:** V2 entry-point/version binding.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A10-EDOD3"></a>

#### A10-EDOD3

**Obligation:** A10-R3.

**Condition:** Target interaction demonstrates the original Goal under the agreed conditions and prescribed target checks succeed.

**VerificationMethod — joint:** Run/observe actual consumer scenario and evaluate Goal effect.

**Expected Evidence:** V3 actual use plus semantic Goal judgment.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A10-EDOD4"></a>

#### A10-EDOD4

**Obligation:** A10-R4.

**Condition:** The final use record states exact environment, release, observations and limitations, with deferred items presented for separate decisions and no invented Customer assent.

**VerificationMethod — joint:** Resolve final refs and inspect claims/role authority.

**Expected Evidence:** V4 final handoff and limitations.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

## Verification and subject review criteria

| ID | Kind | Procedure | Binding |
|---|---|---|---|
| <a id="A10-V1"></a>**A10-V1** | joint | Observe actual authorized application/activation and effective target version. | Published release + target before/after |
| <a id="A10-V2"></a>**A10-V2** | mechanical | Resolve the intended consumer entry point and version actually served. | PATH/route/service/config and effective object |
| <a id="A10-V3"></a>**A10-V3** | joint | Observe Goal through actual use and contracted target checks. | Goal examples + target conditions + effective release |
| <a id="A10-V4"></a>**A10-V4** | joint | Check final attribution, limitations, retained refs and deferred handoff. | Adoption record and recorded decisions |

**Subject questions for the assigned Reviewer:**

- Did the intended user entry point actually use the accepted release?

- Does real observed use achieve the Goal, not only satisfy an installation checklist?

- Are local demonstration, production use and Customer acceptance kept distinct?

Inspection and CorrectionReview authority are defined only in twill-activity; this section supplies subject verification criteria.

## Result payload

<a id="A10-O1"></a>

### A10-O1 — Observed adoption record

Use the existing Twill Result record and attach this subject payload or equivalent real artifacts. These field names are packaging guidance, not a host schema:

| Field | Required meaning |
|---|---|
| `target` | Environment identity, authority, application/activation method and before/after state |
| `effective_release` | Observed version/provenance linked to the identified published release readback |
| `consumer_entry_point` | Actual executable/route/service selection and version Evidence |
| `goal_use` | Concrete interaction, observed output/state and GoalCondition applicability |
| `limits` | Unperformed checks, local/test/production scope and external-effect uncertainty |
| `final_handoff` | Delivered-state refs, review/acceptance refs where actual, deferred proposals for Customer decisions |

All payload claims point to actual artifacts/Evidence and their versions. A proposed output is not accepted. Use the [record mapping](../../../references/record-mapping.en.md) and [subject payload scaffold](../../../assets/subject-result.template.json); do not invent receipts.

## Subject branches and Evidence applicability

**Permitted unchanged/skip behavior:** No template-authorized content skip. An already-applied version still requires the contracted use/version Evidence and recorded result.

**Other exceptions:** Unavailable target authority or inability to observe effective use prevents the corresponding gate. A partial effect is not a new feature request or permission for blind retry. No universal reversal/cleanup or automatic recovery loop is introduced.

**When Evidence becomes inapplicable:** Target configuration, selected runtime/version, route or material operating conditions invalidate affected use Evidence. Publication availability never substitutes for current adopted-state observation.
