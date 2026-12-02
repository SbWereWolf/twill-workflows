# Behavior-preserving improvement — subject Contract clauses

Definitions and processing rules are owned by [twill-activity](../../twill-activity/SKILL.md). These are the **subject-specific input/output conditions, work-method obligations and verification requirements**, not another WorkProtocol. Read the subject algorithm in [SKILL.md](../SKILL.md). A selected criterion is instantiated for this Task; its presence here is not evidence of fulfillment.

## Inputs

| Input | Producer/source | Needed by | Use |
|---|---|---|---|
| Accepted GREEN implementation | the identified GREEN implementation | Preparation | Source, behavior and original checks. |
| Requirements, design and task checks | the accepted RequirementsBaseline, the accepted SolutionDesign, the accepted RED verification bundle | Preparation | What behavior and boundaries must not change. |
| Operator-selected batch analyzer Evidence | Harness and pinned Task operator configuration | Preparation and Execution | Mandatory applicable tools, raw reports, revision/coverage/config provenance, before/after measurements, and explicit missing measurements. |

An incoming reference denotes a specific accepted revision where required. Stated assumptions are not observations. The calling composition identifies producers; external readiness is checked independently of earlier Acceptance.

## Result obligations

<a id="A06-R1"></a>

### A06-R1

A current bounded assessment of all nine applicable structural dimensions supports the selected improvement or the absence of a justified opportunity. Actionable in-scope defects must be addressed by one selected transformation; unknowns must not be disguised as no opportunity.

**Observable output:** Structural assessment with operator-controlled analyzer Evidence and resolvable raw reports, code references, candidate dispositions, and one hypothesis or Reviewer-assessed negative grounds. Missing mandatory measurements cannot become a no-opportunity conclusion.

<a id="A06-R2"></a>

### A06-R2

For a successful attempt, the agreed improvement is evidenced without unrequested behavior and without unsupported performance assertions.

**Observable output:** Before/after qualitative comparison or valid quantitative measurement.

<a id="A06-R3"></a>

### A06-R3

Required behavior and original task checks are preserved for the effective result.

**Observable output:** Applicable GREEN evidence and unchanged expected behavior.

<a id="A06-R4"></a>

### A06-R4

Every branch hands on one explicitly selected effective source: improved result or restored/unchanged the identified GREEN implementation baseline, with recorded disposition and deferred proposals.

**Observable output:** Effective-solution record; skip is a reviewed result, not omitted data.

## Method obligations

<a id="A06-M1"></a>

### A06-M1

Use at most one agreed structural hypothesis. Necessary incremental transformations and focused checks within the same fixed objective are one attempt, not one attempt per edit/commit. Local authorized corrections do not reopen a final failed-attempt decision. No-opportunity and actual restoration follow their existing policy; reassignment or Remediation never authorizes a second hypothesis.

<a id="A06-M2"></a>

### A06-M2

Quantitative claims need test-time/resource measurements under the predeclared protocol with relative measurement uncertainty at most 3%; uncertainty of individual measurements is not automatically significance of the difference.

<a id="A06-M3"></a>

### A06-M3

Qualitative claims require source-grounded improvement in an admitted structural dimension: cohesion, responsibility boundaries, coupling, complexity, duplication, change locality, encapsulation, effect separation, testability or abstraction cost. Use the nine-dimension method; compare the whole affected boundary and trade-offs. No runtime metric is required for a qualitative claim. Preserve behavior; do not change hypothesis or criterion after observing the candidate.

<a id="A06-M4"></a>

### A06-M4

Consume the Harness-selected batch analyzer Evidence first. Require actual execution or an explicitly recorded unresolved failure for every applicable required provider. Confirm scope, source revisions, analyzer versions/configuration and raw report availability. A deterministic interpreter may recommend an existing Twill action when its preconditions are proven; it may not issue semantic Acceptance, assume missing scores are zero or fabricate a Reviewer. For source-grounded semantic decisions inspect only relevant locations and consequences. Actual token/cost reduction claims require first-party usage records.

The [analyzer catalogue](../../../../tooling/README.en.md) and [metric interpretation](../../../../tooling/INTERPRETATION.en.md) are supplementary operational references, not new lifecycle states. A declared manual inspection does not replace a required provider measurement.

Method requirements constrain acquisition of a trustworthy Result. They do not authorize a preferred technology, a broader product goal, or extra mandatory work.

## Subject requirements for Preparation

1. Perform the bounded nine-dimension structural assessment in [the assessment method](assessment.en.md). Locate problems and their consequences; disposition candidates. Unknown essential structure or preservation capability prevents a no-opportunity conclusion. Reuse this assessment in Execution when still applicable instead of repeating it.

2. Select one supported coherent transformation, or document why no worthwhile in-scope candidate remains. Choose qualitative, quantitative or combined grounds before the attempt. Define exact benefit/failure criteria, affected behavior, sufficient preservation checks, and baseline restoration. Reviewer assesses the selected branch before Execution; no automatic self-signed skip.

3. For quantitative claims, specify metric, unit, workload/test selection, environment controls, sampling/repetition design, relative-uncertainty definition and the predefined measurement completion rule. The source fixes 3% maximum uncertainty but supplies no universal estimator. If the needed method cannot be established, do not promise that claim.

These are subject-specific preparation requirements. Admission, plan agreement and phase transitions belong to twill-activity.

## Subject entry and exit conditions

### Preparation.DoR

Inherit [C-PDOR1](../../../references/common-gates.en.md#C-PDOR1), [C-PDOR2](../../../references/common-gates.en.md#C-PDOR2). Add:

<a id="A06-PDOR1"></a>

#### A06-PDOR1

**Obligation:** A06-R1.

**Condition:** The exact GREEN implementation, Task delta, original expectations and relevant Evidence are accessible for structural inspection; baseline test success is known, while sufficiency for the selected transformation must still be assessed.

**VerificationMethod — mechanical:** Resolve implementation and check Evidence.

**Expected Evidence:** Accepted GREEN refs.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A06-PDOR2"></a>

#### A06-PDOR2

**Obligation:** A06-R4.

**Condition:** A reproducible baseline and attempt history are identifiable; no remaining new behavior is delegated to refactoring.

**VerificationMethod — joint:** Read baseline/history and Scope.

**Expected Evidence:** Baseline record and scope assessment.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Preparation.DoD

Inherit [C-PDOD1](../../../references/common-gates.en.md#C-PDOD1), [C-PDOD2](../../../references/common-gates.en.md#C-PDOD2). Add:

<a id="A06-PDOD1"></a>

#### A06-PDOD1

**Obligation:** A06-R1,A06-R2.

**Condition:** The operator-approved analyzer profile is pinned, its required tools/metrics and language applicability are identified, and each required report is either available with source identity, coverage, rules/configuration and evidence refs, or explicitly missing with a blocking dependency. The current nine-dimension assessment has concrete evidence and candidate dispositions. One actionable hypothesis or evidence-backed no-opportunity conclusion is independently assessed; no material unknown is passed off as no opportunity. Benefit, failure and scope criteria are defined before product changes.

**VerificationMethod — semantic:** Review hypothesis and alternative baseline branch.

**Expected Evidence:** Current analyzer manifest, per-tool execution status and raw evidence refs; structural assessment, source/Evidence references, candidate dispositions, proposed plan, claim type and attributed Reviewer decision. A missing mandatory report is a blocking dependency, not a confirmed evidence result.

**Evaluator:** Reviewer.

<a id="A06-PDOD2"></a>

#### A06-PDOD2

**Obligation:** A06-R3,A06-R4.

**Condition:** Plan includes original behavior checks and a source-grounded assessment of their adequacy for this transformation, known gaps, scoped verification and effective-source selection/restoration. Unresolved material preservation gaps prevent admission of code changes. Quantitative branches meet the 3% protocol; purely qualitative branches explicitly make no time/resource claim.

**VerificationMethod — joint:** Inspect baseline, protocol fields and unchanged/rollback outputs.

**Expected Evidence:** Reviewed branch-specific criteria and methods.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Execution.DoR

Inherit [C-EDOR1](../../../references/common-gates.en.md#C-EDOR1), [C-EDOR2](../../../references/common-gates.en.md#C-EDOR2). Add:

<a id="A06-EDOR1"></a>

#### A06-EDOR1

**Obligation:** A06-M1.

**Condition:** The named green baseline and recorded attempt state are available; no previous attempt is being reset.

**VerificationMethod — mechanical:** Read identity and actual attempt history.

**Expected Evidence:** Baseline/attempt refs.

**Evaluator:** Harness or authorized mechanical checker.

<a id="A06-EDOR2"></a>

#### A06-EDOR2

**Obligation:** A06-M2,A06-M3.

**Condition:** Required comparison facilities exist for the admitted claim; a no-opportunity branch requires its actual reviewed grounds, not arbitrary skipping.

**VerificationMethod — joint:** Check planned measurement/inspection capability and permitted disposition.

**Expected Evidence:** Comparison capability or no-opportunity grounds.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

### Execution.DoD

Inherit [C-EDOD1](../../../references/common-gates.en.md#C-EDOD1), [C-EDOD2](../../../references/common-gates.en.md#C-EDOD2). Add:

<a id="A06-EDOD1"></a>

#### A06-EDOD1

**Obligation:** A06-R1.

**Condition:** Each applicable required analyzer/metric has a recoverable baseline/candidate observation with the pinned source/configuration and complete coverage. An absent or incomparable mandatory report is `undetermined` unless original Task authority actually changes the obligation; a manual source reading cannot replace it. The selected opportunity or no-opportunity conclusion is supported by the materially complete, current nine-dimension assessment; all actionable candidates are accounted for. Reviewer checks actual source and consequences rather than only filled fields.

**VerificationMethod — semantic:** Inspect the mapped responsibilities, dependencies, source locations, candidate dispositions and benefit/negative grounds against the original Scope.

**Expected Evidence:** V1 opportunity assessment with analyzer inventory, comparison classification and raw provider Evidence refs.

**Evaluator:** Reviewer.

<a id="A06-EDOD2"></a>

#### A06-EDOD2

**Obligation:** A06-R2.

**Condition:** Successful-branch benefit is established by the predeclared qualitative/quantitative criterion; no-opportunity/failed branches do not claim benefit.

**VerificationMethod — joint:** Compare baseline and candidate; for quantitative claims inspect uncertainty and change estimate under the chosen protocol.

**Expected Evidence:** V2 comparison, claim bounds and uncertainty where applicable.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A06-EDOD3"></a>

#### A06-EDOD3

**Obligation:** A06-R3.

**Condition:** The selected effective source preserves required behavior and original checks.

**VerificationMethod — joint:** Check expectation identity and applicable GREEN on effective source.

**Expected Evidence:** V3 preservation Evidence.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

<a id="A06-EDOD4"></a>

#### A06-EDOD4

**Obligation:** A06-R4.

**Condition:** At most one coherent structural objective was attempted. Unchanged-no-opportunity requires complete supported negative assessment. An unsuccessful/undetermined attempted improvement requires actual restored GREEN identity and evidence; successful restoration is not improvement. An unrestored or unverified effective result is not accepted.

**VerificationMethod — joint:** Inspect attempt, diff/identity, disposition and next-input record.

**Expected Evidence:** V4 effective-source identity and reviewed skip/acceptance grounds.

**Evaluator:** Harness for recorded facts; Reviewer for meaning.

## Verification and subject review criteria

| ID | Kind | Procedure | Binding |
|---|---|---|---|
| <a id="A06-V1"></a>**A06-V1** | semantic | Apply all nine structural dimensions, locate consequential problems, assess candidate feasibility and the grounds for none; Reviewer inspects actual sources. Unknown is not absence. | the identified GREEN implementation baseline and chosen hypothesis |
| <a id="A06-V2"></a>**A06-V2** | joint | Compare the whole affected boundary using the predeclared qualitative/quantitative criterion; inspect shifted complexity, coupling and added abstraction cost. Distinguish uncertainty and actual gain. | Baseline, candidate, conditions and comparison protocol |
| <a id="A06-V3"></a>**A06-V3** | joint | Confirm original behavior and GREEN for the selected effective source. | the accepted RED verification bundle expectations and selected ResultRevision |
| <a id="A06-V4"></a>**A06-V4** | joint | Check attempt history, restored/unchanged/improved identity and disposition. | A06 selected source and actual diff/history |

**Subject questions for the assigned Reviewer:**

- Was the nine-dimension boundary assessment actually performed, and is every unsupported dimension explicit?

- Does a no-opportunity claim withstand the concrete in-scope candidates in the baseline?

- Is the claimed benefit actually supported by the chosen method, without hiding complexity in new helpers?

- Was an unsuccessful attempt replaced by a second hypothesis or extended measurement search?

- Does the next Activity receive the right green source even when no refactoring survives?

Inspection and CorrectionReview authority are defined only in twill-activity; this section supplies subject verification criteria.

## Result payload

<a id="A06-O1"></a>

### A06-O1 — Effective-solution selection

Use the existing Twill Result record and attach this subject payload or equivalent real artifacts. These field names are packaging guidance, not a host schema:

| Field | Required meaning |
|---|---|
| `baseline_ref` | Accepted the identified GREEN implementation source and original check expectation refs |
| `structural_assessment` | Bounded nine-dimension assessment, exact code references, candidate dispositions, and current Evidence; see [record scaffold](../assets/structural-assessment.template.json) |
| `claim` | One hypothesis; qualitative/quantitative/combined; predeclared benefit criterion |
| `attempt` | Whether attempt occurred, candidate identity and applicable history; no new quota |
| `comparison` | Actual observations, measurement uncertainty only when established, semantic structural grounds |
| `effective_source_ref` | Exactly one chosen source: successful candidate or unchanged/restored baseline |
| `disposition` | Improved / unchanged-no-opportunity / unchanged-restored after failed attempt; packaging labels, not new Twill states |
| `deferred_proposals` | Unachieved opportunities/observations without execution permission |

All payload claims point to actual artifacts/Evidence and their versions. A proposed output is not accepted. Use the [record mapping](../../../references/record-mapping.en.md) and [subject payload scaffold](../../../assets/subject-result.template.json); do not invent receipts.

## Subject branches and Evidence applicability

**Permitted unchanged/skip behavior:** Explicitly allowed: no justified improvement AFTER completed source-grounded structural assessment and Reviewer examination; or one unsuccessful attempt followed by actual restoration. Always supply effective_source_ref and reviewed grounds. This is an accounted Activity result, not disappearance from the route.

**Other exceptions:** An incomplete or inconclusive baseline assessment does not trigger skip; obtain already permitted Evidence or record the unmet condition. Once an attempted candidate is classified as failed/undetermined, restore rather than select another hypothesis. Twill Remediation may correct the SAME transformation or its reporting/restoration only under original frozen Findings and gates; it cannot replace an already failed hypothesis or authorize another optimization experiment. If restoring required behavior or required proof is unavailable, do not pretend the skip result is accepted.

**When Evidence becomes inapplicable:** Candidate/baseline/workload or environment changes invalidate affected comparisons. A source whose original checks were changed does not inherit GREEN. No fixed statistical estimator or time budget is introduced.
