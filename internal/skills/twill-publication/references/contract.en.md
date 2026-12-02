# Version publication — subject Contract clauses

Definitions and processing rules are owned by [twill-activity](../../twill-activity/SKILL.md). These are the **subject-specific input/output conditions, work-method obligations and verification requirements**, not another WorkProtocol. Read the subject algorithm in [SKILL.md](../SKILL.md). A selected criterion is instantiated for this Task; its presence here is not evidence of fulfillment.

## Inputs

| Input | Producer/source | Needed by | Use |
|---|---|---|---|
| Accepted release candidate | the accepted release candidate | Preparation | Object and provenance accepted for publication. |
| Publication destination, format and authority | Task/environment | Preparation then actual readiness check | Version naming and access scope are concrete, not guessed. |
| Required release description and documentation | the documentation result, the accepted release candidate | Preparation | Use accepted information; do not invent features. |

An incoming reference denotes a specific accepted revision where required. Stated assumptions are not observations. The calling composition identifies producers; external readiness is checked independently of earlier Acceptance.

## Result obligations

<a id="A09-R1"></a>

### A09-R1

The intended identified candidate is available in the specified publication channel/version.

**Observable output:** Published-object identity and actual location.

<a id="A09-R2"></a>

### A09-R2

Readback confirms that the retrievable object is the accepted candidate or its explicitly verified representation.

**Observable output:** Readback comparison against the accepted release candidate identity.

<a id="A09-R3"></a>

### A09-R3

Release metadata and instructions identify the version and relevant accepted use/application information accurately.

**Observable output:** Release record, documentation and application refs.

<a id="A09-R4"></a>

### A09-R4

The handoff supplies an actual retrievable release and observations sufficient for adoption work without claiming use already occurred.

**Observable output:** Publication receipt/result with explicit environment and limits.

## Method obligations

<a id="A09-M1"></a>

### A09-M1

Use actual channel operations under actual authority; do not invent commands, access rights or registration receipts.

<a id="A09-M2"></a>

### A09-M2

Observe the external effect before repeating after uncertain response; no assumption of safe duplicate publication.

<a id="A09-M3"></a>

### A09-M3

Publish the accepted candidate. Readback is required; do not treat a successful upload response or new filename as identity proof.

Method requirements constrain acquisition of a trustworthy Result. They do not authorize a preferred technology, a broader product goal, or extra mandatory work.

## Subject requirements for Preparation

1. Resolve channel, release identity, access policy and actual supported publication operation. State how consumers read back the object.

2. Decide which exact candidate identity is compared after publication. If transport changes representation, require the already accepted identity/provenance method; do not create an unchecked build.

3. Plan uncertain-response observation and limits. Publication is not Adoption; preparation must not implicitly authorize target installation.

These are subject-specific preparation requirements. Admission, plan agreement and phase transitions belong to twill-activity.

## Subject entry and exit conditions

### Preparation.DoR

Inherit [C-PDOR1](../../../references/common-gates.en.md#C-PDOR1), [C-PDOR2](../../../references/common-gates.en.md#C-PDOR2). Add:

<a id="A09-PDOR1"></a>

#### A09-PDOR1

**Obligation:** A09-R1.

**Condition:** Accepted candidate and required documentation are identifiable and readable.

**VerificationMethod — mechanical:** Resolve the accepted release candidate/the documentation result refs.

**Expected Evidence:** Candidate/input identity.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A09-PDOR2"></a>

#### A09-PDOR2

**Obligation:** A09-R2.

**Condition:** Channel, desired version and possible readback path can be specified.

**VerificationMethod — joint:** Inspect channel configuration and permitted operations.

**Expected Evidence:** Publication target plan.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Preparation.DoD

Inherit [C-PDOD1](../../../references/common-gates.en.md#C-PDOD1), [C-PDOD2](../../../references/common-gates.en.md#C-PDOD2). Add:

<a id="A09-PDOD1"></a>

#### A09-PDOD1

**Obligation:** A09-R1,A09-R2.

**Condition:** Plan names the exact object/version/channel and meaningful readback identity comparison.

**VerificationMethod — joint:** Inspect command/capability and comparison design.

**Expected Evidence:** ExecutionPlan and Evidence method.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A09-PDOD2"></a>

#### A09-PDOD2

**Obligation:** A09-R3,A09-R4.

**Condition:** Metadata, consumer access, uncertain-response handling and publication-versus-use boundary are explicit.

**VerificationMethod — semantic:** Review outputs and permission scope.

**Expected Evidence:** Reviewed output/side-effect plan.

**Evaluator:** Reviewer.

### Execution.DoR

Inherit [C-EDOR1](../../../references/common-gates.en.md#C-EDOR1), [C-EDOR2](../../../references/common-gates.en.md#C-EDOR2). Add:

<a id="A09-EDOR1"></a>

#### A09-EDOR1

**Obligation:** A09-M1.

**Condition:** Actual publication and readback capabilities are available with applicable permission for the named channel/version.

**VerificationMethod — joint:** Confirm access without assuming intended effect already happened.

**Expected Evidence:** Capability/authority observations.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A09-EDOR2"></a>

#### A09-EDOR2

**Obligation:** A09-M2,A09-M3.

**Condition:** The candidate is unchanged and any uncertain prior publication effect is resolved before a possible repeat.

**VerificationMethod — joint:** Compare input identity and inspect target state/history.

**Expected Evidence:** Candidate check and target observation.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Execution.DoD

Inherit [C-EDOD1](../../../references/common-gates.en.md#C-EDOD1), [C-EDOD2](../../../references/common-gates.en.md#C-EDOD2). Add:

<a id="A09-EDOD1"></a>

#### A09-EDOD1

**Obligation:** A09-R1.

**Condition:** The named candidate/version exists at the intended accessible channel.

**VerificationMethod — mechanical:** Observe publication state through the actual channel.

**Expected Evidence:** V1 published object/version receipt.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A09-EDOD2"></a>

#### A09-EDOD2

**Obligation:** A09-R2.

**Condition:** Independent consumer readback matches accepted candidate identity under the agreed method.

**VerificationMethod — mechanical:** Retrieve and compare bytes/identity/provenance as planned.

**Expected Evidence:** V2 readback and identity result.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A09-EDOD3"></a>

#### A09-EDOD3

**Obligation:** A09-R3.

**Condition:** Metadata and applicable use/application refs accurately describe the published Result.

**VerificationMethod — joint:** Resolve release refs and inspect claims against candidate/docs.

**Expected Evidence:** V3 metadata verification.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A09-EDOD4"></a>

#### A09-EDOD4

**Obligation:** A09-R4.

**Condition:** adoption work receives a retrievable identified release, limits and facts, without an unsupported claim of actual installation or Customer use.

**VerificationMethod — semantic:** Review published-versus-in-use distinction and handoff sufficiency.

**Expected Evidence:** V4 publication boundary judgment.

**Evaluator:** Reviewer.

## Verification and subject review criteria

| ID | Kind | Procedure | Binding |
|---|---|---|---|
| <a id="A09-V1"></a>**A09-V1** | mechanical | Observe actual object/version/channel state. | Channel and release identity |
| <a id="A09-V2"></a>**A09-V2** | mechanical | Retrieve using consumer path and compare to the accepted release candidate candidate. | Readback bytes/object identity plus accepted manifest |
| <a id="A09-V3"></a>**A09-V3** | joint | Validate release links and semantic claims. | Release metadata and the documentation result/the accepted release candidate |
| <a id="A09-V4"></a>**A09-V4** | semantic | Confirm publication is reported as availability, not use, and adoption work inputs are sufficient. | Publication Result and stated target boundary |

**Subject questions for the assigned Reviewer:**

- Can the intended consumer actually retrieve the verified candidate?

- Were uploaded and retrieved identities compared rather than inferred from names?

- Are local publication and actual production/Customer use clearly distinguished?

Inspection and CorrectionReview authority are defined only in twill-activity; this section supplies subject verification criteria.

## Result payload

<a id="A09-O1"></a>

### A09-O1 — Published-version record

Use the existing Twill Result record and attach this subject payload or equivalent real artifacts. These field names are packaging guidance, not a host schema:

| Field | Required meaning |
|---|---|
| `accepted_candidate_ref` | Exact the accepted release candidate accepted source/object identity |
| `published_object` | Version, channel location and actual external identity |
| `readback` | Retrieval method, observed bytes/identity, comparison result and Evidence |
| `release_metadata` | Description, documentation and actual application means |
| `effect_state` | Observed publication fact and any unresolved response limitations |
| `adoption_inputs` | Retrieval refs, supported conditions and explicit not-yet-performed target actions |

All payload claims point to actual artifacts/Evidence and their versions. A proposed output is not accepted. Use the [record mapping](../../../references/record-mapping.en.md) and [subject payload scaffold](../../../assets/subject-result.template.json); do not invent receipts.

## Subject branches and Evidence applicability

**Permitted unchanged/skip behavior:** No template-authorized content skip. If the effect already exists, verify its identity and permitted operation outcome instead of silently omitting the Activity.

**Other exceptions:** Lost responses require observation, not blind repeat. A readback mismatch fails the original criterion; it does not authorize using a different candidate. Channel constraints that require unverified product transformation are an integration gap, not permission to weaken identity.

**When Evidence becomes inapplicable:** Different bytes, mutable channel targets, changed access/version mappings or metadata claims invalidate affected publication Evidence. No assumption of indefinite availability from one readback.
