# Preparation — Executor Work

Apply [R01–R06, R23](../../../../language/INVARIANTS.en.md). This guide is an operational application, not another policy source.

## Entry

Require the recorded assignment to Preparation / Work / Executor, the preparation Contract or ActivityTemplate, its predefined DoR/DoD, necessary initial materials and Admission. Use [record conventions](../../../../language/RECORDS.en.md) to distinguish a proposed record from a host fact.

If a criterion requires facts that are the *intended output* of this Activity, report that precise input/output conflict rather than inventing those facts. For discovery work, plan the observations; do not require the discovery to have already happened. For requirement derivation, use Intent, Goal and stated conditions rather than demanding the complete future RequirementsBaseline.

## Work sequence

1. **Locate the obligation.** Identify the Goal, existing Requirement/GoalCondition and permitted Scope. Preserve their identities. Name material unknowns and their sources; do not turn guesses into Customer decisions.
2. **Describe the Result.** State what artifact or observable external state Execution must produce. Define identity/version expectations and intended consumer. Do not substitute a list of agent actions for a result property.
3. **Make DoD inspectable.** For each CompletionCriterion supply its obligation reference, observable condition, required mechanical/semantic method, expected Evidence and result/input binding. Include the Goal question: does this outcome achieve the assigned purpose under the stated conditions? This is part of Inspection, not a new stage.
4. **Make DoR sufficient but non-circular.** State inputs and actual conditions required immediately before Execution. The accepted plan does not by itself prove tool access, input availability or external readiness. Separate an approved empty list from missing criteria.
5. **Choose necessary WorkSteps.** For each step state the input, action, output and how its completion becomes observable. Use available specialist tools where needed; names in a document do not establish capability. Resolve what must be resolved now, not the entire future Task.
6. **Plan verification.** Specify executable commands where they already exist. If creating tests is Execution's subject, specify the procedure/format in which commands will be delivered rather than a fictitious existing command. Record acceptance expectations now without freezing nonexistent test bytes. Execution may refine implementation detail but cannot change the agreed criterion.
7. **Assess SMARFit.** Record evidence/grounds for S, M, A, R. Achievable means justified feasible under explicit assumptions, not a claim of guaranteed runtime success. A mandatory deadline is not invented. Customer-controlled ScheduleExpectation remains separate.
8. **Check preparation DoD.** Evaluate the draft against the predefined preparation criteria. Label Executor checks as self-checks, not Reviewer Acceptance. Route unrelated ideas to proposed DeferredProposal records.
9. **Submit.** Produce the actual plan artifact and its revision. Record SubmitResult and the required Handoff through the selected work binding, verify saved files or managed receipts, and notify the recipient. End the Executor operation. Pending Reviewer approval is not permission to begin Execution; absence of a separate API is not a files-binding blocker.

## Required output

Use [plan.json](../../../../language/records/plan.json) plus Result/Evidence and Handoff records. A draft has `plan_status: proposed`; the host/reference to accepted Preparation establishes acceptance and freezing later. Supply only current necessary links, not the history of deliberation.

## Permitted continuations

Reviewer performs primary Preparation Inspection; initial Findings freeze; any authorized Remediation/CorrectionReview follows. Accepted Preparation allows FreezeExecutionContract. Execution still needs its own Admission. No recursive Preparation and no automatic self-assignment as Reviewer.

## Example boundary

For ActivityType `CatalogueSummary`, Preparation produces a plan to count categories in supplied rows. It does not launch requirements analysis, RED testing, publishing and adoption merely because those names exist in a separate SDLC catalogue. Conversely, for a subject `SolutionDesign`, Preparation plans creation of the engineering design; its Execution creates that design. The two Results are not duplicates.

## Decision completeness

Apply the [decision policy](../../../../language/policies/DECISION-POLICY.en.md) to factual prerequisites (DC01–DC03), SMARFit/plan criteria (DC04), and unresolved original obligations. The submitted plan needs source Evidence and a recorded, attributable outcome for every material assumption. `undetermined` is not approval, and a future subject Result is not a prerequisite to preparing its Activity. These are decisions within existing Preparation, not another phase.
