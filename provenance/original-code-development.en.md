---
name: cal-code-development
description: "Carry out or resume an explicitly assigned code-development Task through the selected ten subject skills, using cal-activity for every Preparation and Execution. Use for this CAL development route, not general code questions or implicit publication/deployment. Research, deployment-only and sprint-specification composition skills are not supplied here."
compatibility: "Requires the sibling cal-activity 1.1.0 and ten subject skills in route.json, a Task root, actual assignments and a notification channel. Ordinary task files are sufficient for independent work; an existing managed Task retains its owner rules. No special CAL registration service is required."
metadata:
  version: "1.0.0"
  layer: "composition"
---

# Code development by Task

Turn the assigned Goal into a verified, available and used code Result by following the selected composition. **This skill chooses which subject Activity is next and binds its inputs; it does not reimplement WorkProtocol or the subject algorithms.** The ten skills are reusable separately and in other explicitly defined compositions.

## 1. Select the real work and the real authority

Read the Customer assignment, repository rules and existing Task materials. Resolve Goal, Scope, Task root, actual Executor/Reviewer assignments, required targets and current state. Use [cal-activity work binding](../cal-activity/references/work-binding.en.md) for recording and transfer before subject Work.

For an independent Task, save/read back task records and notify the named user or agent through the available channel. A needed Customer decision may use a question tool or an addressed message. No extra CAL server is required. For an ERP/Poise-managed Task, use its established public ownership/transition rules instead of a shadow state store. Notifications are part of Handoff; sending is not proof of reading.

Using this skill selects the full route below; it does not expand the product Goal or grant new access to deployment targets. Resolve genuinely missing essential decisions at their relevant gate. Do not claim that a local demonstration is authorized production use. Do not create a new role called coordinator: composition is a responsibility of the already assigned participant; semantic review belongs to Reviewer and continuation after repeated ScopeDeviation belongs to Customer.

## 2. Load the route, not all subject instructions

Read [route.json](route.json) and [handoff-map.json](handoff-map.json). They define this composition, not CAL's universe of ActivityType values. A01–A10 are route slot IDs, not runtime Activity identities.

| Slot | Subject skill | Distinct subject Result |
|---|---|---|
| A01 | [cal-to-be](../cal-to-be/SKILL.md) | Requirements and conditions sufficient for the stated Goal |
| A02 | [cal-as-is](../cal-as-is/SKILL.md) | Verified relevant baseline, constraints and gap relative to TO-BE |
| A03 | [cal-solution-planning](../cal-solution-planning/SKILL.md) | Engineering SolutionDesign for satisfying Requirements |
| A04 | [cal-red-tests](../cal-red-tests/SKILL.md) | Runnable checks with meaningful RED for the new behavior |
| A05 | [cal-green-implementation](../cal-green-implementation/SKILL.md) | Implementation with the agreed checks GREEN |
| A06 | [cal-refactoring](../cal-refactoring/SKILL.md) | Demonstrated improvement or justified unchanged/restored GREEN source |
| A07 | [cal-documentation](../cal-documentation/SKILL.md) | Accurate requirement-linked use/maintenance documentation |
| A08 | [cal-integration](../cal-integration/SKILL.md) | Combined, identified and fully checked release candidate |
| A09 | [cal-publication](../cal-publication/SKILL.md) | Identified published candidate verified through consumer readback |
| A10 | [cal-adoption](../cal-adoption/SKILL.md) | Intended version actually used through the intended entry point |

Load only the current subject skill and its contract reference, shared gate clauses, and cal-activity's assigned-operation guide. Do not preload all ten algorithms, old conversations or evaluation answers. A03 creates a SolutionDesign; it is not the Preparation phase of the entire Task and does not add a third Phase.

## 3. Resume from facts rather than starting over

Resolve existing Task records before choosing work. The optional [progress index](assets/task-progress.template.json) is an index into actual records, not independent acceptance authority. Keep its slot-to-Activity-instance mapping stable.

- If an Activity/Phase/Operation is already in progress, resume it using its Contract, Handoff, register and recorded WorkStep. Do not regenerate accepted Preparation.
- If an Execution has actual Acceptance, verify its ResultRevision and required Evidence references before using it as an upstream result. Historical sample decisions are not acceptance of this Task.
- The next uncompleted route slot is eligible for its own Preparation checks only after the preceding Activity has its required accepted Result. Never infer Acceptance from file presence, a checkmark, a prior release name, or the next slot number.
- A recorded NonAcceptance, unresolved required decision, or failed gate is not permission to skip a slot, open another findings package, restart with a new Activity ID, or silently create an equivalent Task.
- If recorded state conflicts, identify the conflicting records and notify the appropriate participant. Do not choose the most convenient interpretation or overwrite history.

The context and invocation mapping is in [composition binding](references/composition.en.md). The reusable subject interface is in [subject binding](../../references/subject-binding.en.md).

## 4. Bind the current Activity and use cal-activity

For the current slot, resolve `subject_skill` and `activity_template_ref` from route.json. Keep the descriptor and definition-file revisions identifiable. Fill the existing [operation context](../cal-activity/assets/templates/operation-context.json) from actual assignment/state and inputs, not from examples.

During **Preparation**, pass the subject skill's goal, inputs, subject preparation requirements, gates, output obligations and WorkSteps to [cal-activity](../cal-activity/SKILL.md). Concretize only this imminent ExecutionPlan. Future subject requirements may be refined when their Preparation starts; accepted RequirementsBaseline and the active execution Contract remain fixed. SMARFit does not invent a deadline.

During **Execution**, use the accepted ExecutionPlan and the current subject WorkSteps. Each step must produce its stated artifact/observation using the specified method, with applicable Evidence. Do not substitute a prose intention for source changes, test execution, publication readback or target-use observation.

During **Inspection, Remediation or CorrectionReview**, keep the same Activity identity and FindingsRegister. Follow cal-activity; the subject skill supplies criteria and original obligations, not another lifecycle. This composition grants no additional findings windows, new attempt rights or direct inter-role dialogue.

At each role boundary, record and send the Handoff through the chosen binding. Continue only with a role/operation actually assigned by the task rules. One technical agent may undertake separately assigned roles; do not call that independent review or invent a subagent. If a real recipient is not reachable, transfer to the designated Customer channel for the necessary decision rather than pretending delivery.

## 5. Carry the actual Result to the next Activity

Use each incoming edge of handoff-map.json to resolve the current accepted producer output and its version. The record's `output_id` denotes an output kind, not the Result's unique identity. Upstream Acceptance is an input, not a substitute for the current DoR.

Before moving to a later slot:

1. Confirm that the current Execution has its required Acceptance, including the original DoD and no open mandatory Findings, through cal-activity. A Submission alone is not enough.
2. Record the effective output, its ResultRevision, decision and Evidence references in the Task materials and slot index.
3. Send the completion Handoff with the next requested subject work and the relevant upstream references. Notification must not add requirements.
4. Evaluate the next Activity's own prerequisites. Reuse applicable Evidence; refresh only material changes, without reopening accepted obligations or repeating a complete prior inspection.

### Two accounted unchanged branches

**A06:** retain its place in the route. On no justified improvement, or on the authorized single failed attempt with actual restoration, pass the exact unchanged/restored GREEN source and the reviewed grounds. Do not run a second improvement experiment through remediation or label missing work as a successful skip.

**A07:** evaluate code changes against the starting Task baseline, not merely A06's diff. An unchanged A06 does not authorize omission of documentation after A05 changed code. With code changes, existing accurate text is acceptable only with the required Requirement mapping and verification. The agreed no-code branch still produces an attributable result and references.

No other route omission is authorized by this skill. An empty merge or already-published/already-applied version still needs its prescribed identity and observation Evidence.

## 6. Close the assigned Task, not a checklist alone

The Task result is supported when all ten route slots have their actual accepted outputs (including authorized unchanged dispositions), the final effective-use result satisfies the original Task Goal, and applicable Task-level obligations are confirmed.

A08's checked candidate, A09's read-back object and A10's effective version must be connected by the identity/provenance method established for this Task. Do not publish an unchecked rebuild or infer adoption from publication alone.

Assemble a concise delivery record: source/change identity, checked release, publication/access facts, effective use, relevant Evidence, actual acceptance records, limitations and DeferredProposals for Customer decisions. Use existing task completion/ownership rules and send the final Handoff. Do not add a new generic approval role or another complete audit after the agreed confirmations.

Do not automatically implement DeferredBacklog or extend the Task to post-delivery defects. Source and recipient truth govern all claims: local publication stays local, an untested path stays untested, and no instruction file proves physical execution isolation.

## Examples and verification boundary

[Invocation and resumption examples](examples/invocations.en.md) show reading this composition with the subject/core skills. They are instructions, not fictitious tool commands. The suite's offline checks validate packaging and declared-state routing; they neither run subagents nor establish semantic correctness of a new product.
