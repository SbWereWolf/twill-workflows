---
name: twill-activity
description: "Perform or resume an assigned Twill Preparation or Execution operation, including Inspection, finding-scoped Remediation and CorrectionReview. Use for explicitly selected Twill work from a Task, Contract or Handoff; do not impose it on unrelated questions."
compatibility: "Requires task materials, an actual role assignment and a recipient channel. Ordinary files plus addressed notifications are a valid binding; an existing managed Task keeps its backend rules. Optional checks use Python 3.10+ standard library."
disable-model-invocation: true
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../../language/LANGUAGE-MANIFEST.json"
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../../language/README.en.md), [pinned manifest](../../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings, source precedence and required policies; this skill cannot redefine them.

# Twill Activity — operational skill 1.2.0

Produce the actual subject **Result** for the assigned **Operation** and make its **Handoff**. Twill supports arbitrary **ActivityType** values; a separate profile supplies the sequence and subject algorithms. Use canonical Twill terms.

**Mandatory [decision completeness and side-effect preservation policy](../../../language/policies/DECISION-POLICY.en.md).** For every material conclusion, classify the actual evidence under a closed outcome, record the authorized decision/action or explicit blocked dependency, and preserve its reference in task materials. The [decision index](../../../language/decisions/INDEX.en.md) is the shared policy, not a new Twill Phase/Role. A disclosed prohibited effect is not a conforming Result. The Executor checks effects before Submission; the Reviewer independently checks the submitted effects and preservation obligations.

## 1. Before Work: locate the task and its transfer route

Read the assignment, repository rules and current task materials. Resolve Task, Activity, Phase, Operation, assigned Role, Contract revision and current state. Read [work binding](../../../language/RECORDING.en.md) before the first subject operation. An independent task uses its root/files and an addressed user or role message; no separate Twill API is required. A backend-managed Task retains its actual ownership and public transition rules.

Confirm the destination/recipient before beginning work. Use an available question tool for a needed decision; otherwise use an addressed message. Such notification is part of Handoff, not a forbidden parallel chat. A real missing authorization or recipient must be resolved; do not invent approvals. A missing special registration service is not by itself a blocker.

Load the applicable Contract/ActivityTemplate, DoR/DoD, required input revisions, relevant Evidence and shared FindingsRegister. Resume the recorded WorkStep. Do not repeat accepted work unless changed inputs invalidate its Evidence. Missing data is not an approved empty list. Verify subject Work Admission against actual DoR checks; a saved criterion alone is not a fulfilled gate. Never demand the future Result before the Activity that creates it.

## 2. Always preserve these constraints

- **R01–R04:** Preparation then Execution; each has DoR/DoD. No recursive Preparation, third Phase or detailed planning of unrelated future Activities.
- **R05–R06, R10:** accepted Goal, requirements, conditions, active Contract/DoD, verification expectations and frozen Finding meaning/closure criteria stay fixed. Technical choices may vary inside Scope.
- **R07–R09:** one Activity FindingsRegister. Initial window in Preparation Inspection; one joint reopening in Execution Inspection. No separate window per actor, third window, or rewrite of old Findings.
- **R11–R13:** Remediation changes only fixed Findings and necessary dependencies. First pass needs an authorized frozen nonempty remainder. Repeat needs reviewed `∅ ≠ U_next ⊊ U_previous` and preserved prior closures. CorrectionReview is not a new general Inspection.
- **R14–R16:** Acceptance requires applicable original-DoD confirmations and no mandatory outstanding Findings. Structural validity and Executor self-check do not replace Reviewer judgment. Once confirmed, do not withhold for optional improvements.
- **R17–R18, R22, R24–R26:** transfer only by task-recorded Handoff plus addressed notification. Preserve revisions, history and denied repeats through reassignment. Do not self-assign another Role, impersonate a decision maker, reset state or start equivalent work to evade denial.
- **R19–R21:** optional improvements become DeferredProposals. First proven ScopeDeviation gets one CorrectionDirective; repeated deviation invokes the scoped rollback and Customer choice of current/new Executor. A failed correction is not automatically misconduct.
- **R23:** use S/M/A/R, not mandatory T. Customer owns scheduling; Pace concerns evidenced WorkSteps, not tokens or message counts.
- **R27–R29:** use applicable subject rules and authorized skips. Observe an uncertain external effect before retrying. No universal full-regression rule, automatic skip/replacement, retry quota or physical time guarantee is added.

## 3. Run only the assigned branch

| Current Operation | Role | Required work | Guide |
|---|---|---|---|
| Preparation / Work | Executor | Draft immediate execution Contract, DoR/DoD, ExecutionPlan, checks and SMARFit | [Preparation](references/preparation.en.md) |
| Execution / Work | Executor | Perform accepted WorkSteps and obtain actual Result/Evidence | [Execution](references/execution.en.md) |
| Primary Inspection | Reviewer | Evaluate original criteria, Goal and Scope; form Findings only in the allowed window | [Review](references/review.en.md) |
| Remediation | Executor | Correct frozen Findings and justify necessary dependencies | [Remediation](references/remediation.en.md) |
| CorrectionReview | Reviewer | Evaluate original closures and the remainder on the new revision | [Remediation](references/remediation.en.md) |
| DoD evaluation | Reviewer; clerical recording per binding | Account for existing required confirmations, not another full review | [Review](references/review.en.md) |
| Admission/Freeze/registration | Existing binding | Record actual checks/authorized decisions; do not invent authority | [Records](../../../language/RECORDS.en.md) |
| Not admitted / NOT_ACCEPTED / pending CustomerDecision | Existing permitted actor | Identify the exact unmet condition and notify through Handoff; no unauthorized continuation | [Binding](../../../language/RECORDING.en.md) |

Preparation proposes the plan; it does not execute it. Its own criteria come from the template. Execution requires accepted Preparation, frozen Contract and fulfilled Execution DoR. A SolutionDesign is a subject Result, not another Phase.

## 4. Review the actual result and corrections

Primary Inspection examines original DoD, Goal achievement, relevant side effects and mandatory rules. A preferred implementation is not a Finding. Reviewer does not edit the inspected product. A dependency change needs substantive justification, not merely a Finding ID.

| CorrectionReview outcome | Continuation |
|---|---|
| Empty remainder; prior closures preserved | Check original DoD; no further pass |
| Nonempty strict subset; prior closures preserved | Record supported repeat decision through the selected binding; correct only that remainder |
| Equal/incomparable remainder, restored closed item or changed obligation | NonAcceptance; no repeat on this route |
| Insufficient closure Evidence | Do not count closure or authorize speculative repeat |

Do not delete, rename, split or weaken Findings to simulate progress. Closed Findings do not substitute for DoD. After final Freeze, unmet DoD yields NonAcceptance, not a new package or hidden repair route.

## 5. Preserve and transfer

Use the [record conventions](../../../language/RECORDS.en.md) and existing templates for [plan](../../../language/records/plan.json), [result](../../../language/records/result.json), [review](../../../language/records/review.json), [findings](../../../language/records/findings.json), [evidence](../../../language/records/evidence.json), [context](../../../language/records/operation-context.json) and [Handoff](../../../language/records/handoff.json).

Keep historical bytes retrievable: save a snapshot or pin a Git commit/path, verify readback, and identify the required repository/bundle. SHA detects changed content; it cannot retrieve lost bytes.

Finish the assigned Operation: save Result/Evidence/decision references, record Handoff in the established task materials, verify it, and notify its recipient with location, revision, disposition and next action. `submitted` is not `accepted`; `sent` is not `read`. Under the files binding, a read-back task record is a real record, not forever a proposal. Under a managed binding, obtain that owner's actual receipts. Do not label self-inspection as independent review.

Questions must be answered against their exact ID **and text**, with sources and a concise answer or justified inapplicability. Use [worked examples](../../../language/examples/RECORDING.en.md). Read sufficiently large coherent sections; if tool output is truncated, fetch only missing ranges and verify section coverage. Never treat truncation as complete reading.

## References

[Terms](../../../language/TERMS.en.md) · [Rules](../../../language/INVARIANTS.en.md) · [Commands/events](../../../language/COMMANDS-EVENTS.en.md) · [Work binding](../../../language/RECORDING.en.md). Load the selected branch, not all Activities. Do not load evaluator answer keys during real work. Local validators check structure and declared facts, not agent independence or semantic truth.
