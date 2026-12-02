---
name: twill-maintain-software
description: "Perform the assigned corrective/adaptive maintenance change against known behavior and a defined compatibility objective. Use for the Task Goal 'software_maintenance'. Only perform the contracted outcome; do not add unrelated software development, release or deployment."
compatibility: "Readable internal dependencies, task files or established managed ownership, and actual role assignments. No additional Twill service required."
disable-model-invocation: false
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../language/LANGUAGE-MANIFEST.json"
  version: "3.0.0"
  layer: "task-goal"
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../language/README.en.md), [pinned manifest](../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings, source precedence and required policies; this skill cannot redefine them.

# twill-maintain-software

## Task Goal and boundary

**Goal:** Perform the assigned corrective/adaptive maintenance change against known behavior and a defined compatibility objective.

**Final Result:** Verified maintainable code change and documentation against the specified maintenance objective; release/use only if separately selected.

Only perform the contracted outcome; do not add unrelated software development, release or deployment.

## 1. Establish verified understanding before dependent work

Always read [the factual-basis policy](../../language/policies/UNDERSTANDING.en.md). Understand **TO-BE**, **AS-IS** and the exact gap. Check completeness and consistency even when Customer supplied all three. Independently verify every factual premise by existing commands and observed results, data/config/source reads or applicable authoritative sources, **without writing new code**. Customer may be honestly mistaken. Reuse only applicable verified results recorded in Task materials, with evidence identity; do not redo their valid work. Clarify material contradictions with Customer and do not proceed on unresolved premises.

This is prerequisite work within the existing Twill intake/Preparation/DoR, not a third Phase or an artificial predecessor Activity. The outcome of the research itself need not be known in advance. Record desired knowledge, confirmed starting facts and bounded research questions rather than assuming the answer.

**Every material conclusion has a closed authorized disposition.** Apply [the decision policy](../../language/policies/DECISION-POLICY.en.md) and its [class index](../../language/decisions/INDEX.en.md) to WorkStep outcomes, factual gaps, side effects, Reviewer conclusions, Goal acceptance and delivery. For each material observation record the original obligation, actual Evidence or its absence, classified outcome, authorized decision and actual continuation (or explicit blocked/pending dependency). A disclosed prohibited effect is not success.

## 2. Bind this Goal, not an inherited route

Read [workflow](workflow.json), [goal-specific binding](binding.en.md), and [composition rules](../../language/policies/COMPOSITION.en.md). Requirements belong to this Task Goal. Subject skills are tools for obtaining its Result under Twill; their historical development-profile assumptions do not impose fictional Activities. Apply only the stated goal-specific variants before freezing the concrete Contract. Never silently alter an active obligation or Twill authority.

Select the current Activity from actual recorded state. Resolve inputs and previously verified results, then read only its internal subject instructions and the assigned branch of [twill-activity](../../internal/skills/twill-activity/SKILL.md). Internal skills are explicitly read dependencies, not automatically selected goals or a permission to bypass host denials.

## 3. Compose the subject results

| Node / Activity Goal | Subject method | Required inputs | Result outputs | Activation |
|---|---|---|---|---|
| requirements — Clarify the actual changed obligation | [twill-to-be](../../internal/skills/twill-to-be/SKILL.md) | maintenance_request | requirements | required |
| baseline — Establish the relevant existing behavior | [twill-as-is](../../internal/skills/twill-as-is/SKILL.md) | requirements, source | baseline | required |
| design — Design the maintenance change | [twill-solution-planning](../../internal/skills/twill-solution-planning/SKILL.md) | requirements, baseline, rules | design | required |
| tests — Provide valid checks and preservation coverage | [twill-test-package-development](../../internal/skills/twill-test-package-development/SKILL.md) | requirements, baseline, design | tests | required |
| implementation — Apply the maintenance change and prove checks | [twill-green-implementation](../../internal/skills/twill-green-implementation/SKILL.md) | requirements, baseline, design, tests | implementation | required |
| documentation — Account for maintenance documentation | [twill-documentation](../../internal/skills/twill-documentation/SKILL.md) | requirements, baseline, implementation, tests | documentation | required |

The concrete selected node is described by its `bindings/` record. Source WorkSteps may be specialized by the Goal, not by arbitrary reinterpretation by Executor. Existing verified outputs may be reused when applicable; understanding and factual verification are never skipped.

## 4. Perform the actual work and preserve authority

Concretize only the imminent Preparation/Execution Contract with DoR/DoD and SMAR without compulsory T. Do the subject work, collect current Evidence, and use Twill Inspection and finding-scoped corrections. The Reviewer judges the assigned Result; the Executor does not self-accept. One Activity retains one register and one joint reopening; a repeat needs strictly decreasing nonempty outstanding Findings with prior closures preserved.

Use actual files/readback plus addressed notifications for independently managed work, or existing managed task ownership where applicable. No remote registration service is assumed. Record a real decision only when it occurred; notifications do not imply recipient acknowledgment. Continue through the authorized task mechanism, not a private agent chat. Resume the recorded Operation without resetting history. Repeated ScopeDeviation requires CustomerDecision, not automatic replacement.

## 5. Verify the Task Result and transfer

**Delivery is mandatory for this Task Goal.** Apply [the Task Result delivery policy](../../language/policies/DELIVERY.en.md). Resolve the intended recipient and destination before dependent work; deliver the actual accepted Result there, observe its identity/accessibility, and send the addressed notification. For a service, deliver its outcome report as well as verify the requested effect. Existing placement may satisfy delivery; do not add an artificial integration/release Activity. A destination may be agreed during work; an unknown destination never counts as fulfilled.


Required final predicates: `understanding_verified`, `maintenance_objective_verified`, `compatibility_verified`, `evidence_current`, `documentation_accounted`, `all_activity_acceptances`, `delivery_target_resolved`, `delivery_result_verified_at_target`, `delivery_notification_sent`, `delivery_evidence_recorded`.

Each predicate needs actual applicable observations or attributed semantic judgment, not a filled checkbox. A negative assessed object may produce a valid assessment report; a failed requested state change is not success. Record unresolved obligations and stop at the role/Task boundary when Twill requires it. Do not manufacture evidence, proceed on Customer assurance alone, or add work to make the outcome look successful.

Use the underlying Handoff fields with result/input versions, criteria evidence, decisions and permitted continuation. Keep primary sources reachable without full chat history. The target may be one identified report, not a release pipeline. Read evaluator expected answers only when acting as a designated test evaluator, never during an actual task run.
