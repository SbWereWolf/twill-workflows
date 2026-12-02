# Twill decision completeness and preservation — normative Task-wide policy (2.2.0)

**Scope.** This policy applies to every current and future Task Goal composition, every selected Subject Activity WorkStep, and each assigned Twill Operation. It specifies how to act on conclusions, not a new Phase, Activity, Role, state machine, API or source of Task Requirements. Apply it **only to Contracts concretized after adopting 2.2.0**; do not retrospectively rewrite an already frozen Contract, Requirement, Finding or accepted DoD. Preserve the original Twill R01–R29.

## P01 — Close each material conclusion by an authorized decision

A *material conclusion* is an assessment that can affect an applicable Requirement, Goal/DoR/DoD, Scope, preserved existing behavior, a material side effect, Evidence applicability, Finding closure, permission for another action, subject Result suitability, target state, delivery, acceptance or authorized continuation. Routine raw data and tool output are not each separate management decisions. **Before relying on them**, identify the material conclusion that uses them and close that assessment.

A valid decision record is complete only when it provides:

`original obligation/decision context → actual observed input and ResultRevision → Evidence reference or explicit unavailable-Evidence record → assessment → one closed outcome → actor-authorized decision → performed action or attributed pending/blocked decision → actual effect and permitted continuation → task-recorded reference/Handoff`.

For every selected subject WorkStep use the recorded WorkStep ID and its own expected Result, method and conditions. The first evaluation is **DC05** (step Result), and applicable subject-specific classes refine it. For every Goal completion predicate use **DC17/DC24** as applicable plus the original goal binding. No criterion is confirmed merely by selecting an outcome name. Identifying a problem without selecting/recording its prescribed consequence is incomplete work.

## P02 — Exhaustive classes, not invented continuations

[Decision class index](../decisions/INDEX.en.md) locates the normative [closed decision tables](../decisions/decision-classes.json). [Action types](../decisions/action-types.json) defines the finite authorized action vocabulary and role/operation contexts. A table is a **local mapping of Twill obligations**, not new Twill Commands or object schema. The identifiers `DCxx` and action-type names are analytical/packaging labels only.

Each class lists mutually distinguished outcome categories and **exactly one prescribed action per applicable role/operation context**. Inconclusive, refuted, stale, inaccessible, contradictory and insufficient-evidence outcomes are first-class outcomes, not implicit success. For multiple observations, classify each independently; failure of a mandatory original criterion controls Acceptance even when another criterion passes.

Use the original WorkProtocol for any actual state transition. If the actor lacks the listed authority or capability, the authorized conclusion is a recorded **pending/unperformed** decision and stop of dependent work, not self-assignment or a substitute action. If an unfamiliar material conclusion has no subject-specific table, evaluate it under DC05/DC06 against the *original* obligation and present the exact missing decision to the authorized Role. This is not a license to invent a continuation.

**No free-form `otherwise choose what seems best` branch.** An accepted negative external assessment can be the desired Result; an uncompleted state-change Goal cannot be passed by sending its failure report. Permission to omit a subject step exists only where its accepted Task-specific Contract permits it. A refusal to complete an unverified criterion is a decision, but it needs an attributed record and permitted continuation.

## P03 — Side-effect and preservation obligation for new Contracts

**Executor must not knowingly present a Result as conforming if its changes cause a confirmed unauthorized side effect, breach applicable preserved behavior/state, or exceed Scope. Disclosure is not compliance.** Necessary dependencies are allowed when justified by original Goal/Scope and applicable authorization; known changes explicitly allowed by the Contract are also permitted. Unimplemented optional ideas are DeferredProposals, not violations. Undetermined material compliance remains unconfirmed, never silently passed.

Before Submission the Executor must identify materially affected objects, users, integrations, configurations, data and existing behaviors/states **to the extent implicated by the authorized change**; check applicable compatibility/preservation obligations with the contracted methods; retain source/effect observations; and correct prohibited effects *within current authorized Work* or record the exact unfulfilled original criterion and obtain the authorized continuation. Do **not** add an unlimited full-system audit or claim that finite tests exclude all possible effects.

Reviewer must independently inspect affected boundaries against the same original obligations and current ResultRevision, verify the Executor's effect evidence rather than merely endorse its prose, and apply DC07, DC08 and DC09. A proven original-obligation breach becomes a Finding **only in the permitted primary FindingsWindow**. After final Freeze, a failed DoD gives NonAcceptance without another FindingsWindow; CorrectionReview checks only frozen Findings and their necessary affected invariants. Mere technical failure is not automatically ScopeDeviation.

**Classification:**

| Material effect | Executor Work | Reviewer primary Inspection | Reviewer CorrectionReview |
|---|---|---|---|
| Necessary and authorized | Record why and verify affected obligations | Confirm compliance independently | Check original closure and necessary affected obligations |
| Explicitly permitted by original Contract | Record permission and evidence | Confirm permission and preservation | Check existing closure/affected effects |
| Prohibited within authorized Scope | Correct before conforming Submission; otherwise report unmet obligation | Register a grounded Finding in open window; no Acceptance while breached | NonAcceptance on original unsatisfied closure/DoD; no new Finding |
| Actual out-of-Scope change | Remove reversible unauthorized change or report authorized handling | Apply existing ScopeDeviation classification and required decision | Do not invent a new Findings window or authorization |
| Material effect undetermined | Obtain agreed evidence, or record blocker and stop dependent work | Withhold original applicable criterion | Do not validate unknown closure; NonAcceptance when original DoD not met |
| Unimplemented optional improvement | DeferredProposal; do not implement | Optional proposal; not an Acceptance blocker | Ignore for mandatory closure |

Classify an applied unauthorized change as out-of-Scope, not as an innocent optional idea. An additional **permitted** effect need not be prohibited merely because it was not the primary objective. Preserve existing properties required by original obligations and applicable compatibility constraints, not every imaginable unknown property.

## P04 — Separate correction from findings-controlled remediation

During admitted Executor Work, fixing the Result against its original requirements is ordinary subject Work. Once ResultRevision has been submitted, changes require the designated authorized Operation. A confirmed Finding is admitted into one Activity FindingsRegister only during its permitted primary window. First RemediationPass is allowed on a frozen nonempty remainder and proper authorization; a **repeat** requires verified `∅ ≠ U_next ⊊ U_previous` and preserved earlier closures, never a mere lower count or an unverifiable closure. CorrectionReview neither redoes Inspection nor creates new Findings. Repeated confirmed ScopeDeviation goes to Customer `keep|replace`; a failed test or fix alone does not invoke discipline.

No automatic equivalent Task, renamed Finding, extra window, reset via another agent, or new retry budget. When continuation is not authorized, record NonAcceptance/blocked status and hand off the actual decision dependency. Do not claim a physical time guarantee inside one Operation.

## P05 — Distinct authorities and real recorded consequences

- **Executor** creates WorkStep Results, performs allowed pre-Submission corrections, records factual evidence, raises unmet obligations and proposes work/deferral; never self-accepts.
- **Reviewer** independently evaluates original criteria, effects, Findings/closure and Acceptance/NonAcceptance under its assigned Operation; never repairs the inspected Result or changes Customer Goal.
- **Customer** owns Goal/Scope decisions and the `keep|replace` choice after repeated confirmed deviation; silence is not consent.
- **Harness/selected task binding** mechanically preserves state/authority and records actual decisions; ordinary task files + readback + addressed notification remain valid for independent Tasks. No special Twill service is required. An ERP/Poise-managed Task retains its own ownership/transition rules.

For a decision that cannot yet be obtained, record `decision_status: pending` or the available task-equivalent with the named authorized actor, exact predicate and blocked continuation. **Pending is not Accepted.** Do not fabricate an actor decision or host receipt. An Executor's independent self-check does not establish a Reviewer judgment, even if the same technical model later occupies a separate assigned context.

## P06 — Goal completion and delivery

All selected subject Results must be checked against the original Task Goal; a single Activity or an authorized unchanged outcome can suffice. Delivery of the final Task Result to the Customer-designated/authorized location is mandatory for every Goal, including report-only and service Tasks. Verify the actual target ResultRevision/identity and send addressed notification; a draft is not sent, and sent is not read. A correctly delivered negative assessment report may fulfill an assessment Task. A correctly delivered failure report does **not** mean an unsuccessful migration, service restoration, implementation or deployment succeeded.

Unknown external effect: observe the target before repeating the operation (DC20). A local `published` record is not proof of remote target update. A Task may end as nonaccepted/blocked, with an honest delivered deficiency, but may not be labeled successfully completed without its original Goal and delivery predicates.

## P07 — No blanket extra process

This policy is executed within existing `Work`, `Inspection`, `CorrectionReview`, `DoDValidation` and Handoff. It creates no additional review round, Activity, rework loop, interview, approval ceremony or universal full-regression requirement. Each WorkStep/Goal result is recorded with one concise decision reference; repeated evidence can be linked rather than duplicated. The tables do not authorize product changes or external actions by themselves.

### Operational references

- [Closed decision tables](../decisions/decision-classes.json)
- [Action types and authority](../decisions/action-types.json)
- [Class index](../decisions/INDEX.en.md)
- [Subject and Goal decision coverage](../../catalogue/decision-coverage.json)
- [Material decision record example](../records/material-decision.template.json)
- [Original Twill invariants](../INVARIANTS.en.md)


The subject/Goal coverage map is a **consumer-package audit artifact**, not a definition of ActivityType or a restriction on which Activities Twill can express. Its location is [catalogue/decision-coverage.json](../../catalogue/decision-coverage.json). Language rules remain applicable independently of this particular catalogue.
