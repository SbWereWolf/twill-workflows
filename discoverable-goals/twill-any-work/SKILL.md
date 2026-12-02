---
name: twill-any-work
description: "Carry out an arbitrary Customer-selected activity or custom workflow using Twill Preparation and Execution. Use when the requested process is not supplied by a specialized Twill goal skill, or the Customer explicitly chooses a custom process."
compatibility: "Readable canonical twill-activity dependencies, established Task ownership and actual role assignments. No additional Twill service required."
disable-model-invocation: false
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../language/LANGUAGE-MANIFEST.json"
  version: "1.0.0"
  layer: "public-workflow"
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../language/README.en.md), [pinned manifest](../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings and source precedence; this entry does not redefine them.

# twill-any-work

## Select the requested activity

Obtain the Customer's Goal, Scope, required Result, chosen activity or process, applicable inputs, Executor, independent Reviewer and established Task owner. Preserve an explicitly selected specialized Twill workflow. This generic entry is not a new native Task Goal or a fallback for missing required configuration.

Use an existing suitable ActivityType/ActivityTemplate or concretize the Customer's arbitrary subject work through the [composition policy](../../language/policies/COMPOSITION.en.md). A custom process may contain several Activities; preserve its agreed sequence and dependencies. Concretize only the imminent Activity. Do not add a software lifecycle, code changes, tests, refactoring, release or deployment unless the actual subject requires them. An ordinary question does not itself create a Task.

## Establish the factual basis

Read the [understanding policy](../../language/policies/UNDERSTANDING.en.md). Establish TO-BE, AS-IS and the relevant gap. Independently verify factual premises using existing observations and applicable recorded Evidence, **without writing new code**. Customer may be honestly mistaken. Reuse applicable verified Task results; resolve material contradictions before dependent work. Missing inputs or authority remain explicit unmet conditions, not invented defaults or approvals.

## Apply the existing two-phase Activity

Read the complete [twill-activity entry](../../internal/skills/twill-activity/SKILL.md), then only its assigned Operation and the chosen subject instructions. This dependency is the universal processing owner; there is no fixed subject workflow.json for arbitrary work. Resume actual Task state rather than inferring it from this document.

Preparation produces the immediate Execution Contract and plan with concrete DoR/DoD, methods, Evidence and SMARFit. Follow the canonical [Preparation operation](../../internal/skills/twill-activity/references/preparation.en.md). A written plan or fixture approval is not actual independent Acceptance.

Execution requires actually accepted Preparation, an identifiable frozen Contract and current fulfilled Execution DoR. Record the separate actual Admission after readiness confirmation and before subject Work; do not require Admission as its own prerequisite. Follow the canonical [Execution operation](../../internal/skills/twill-activity/references/execution.en.md) to perform the accepted work and obtain its actual Result. Without those prerequisites, record the unmet condition and do not perform the dependent subject action. Preparation and Execution are the two Phases; a subject design or nested process does not create recursive Preparation or a third Phase.

## Inspect, preserve and transfer

Use the assigned independent [Inspection](../../internal/skills/twill-activity/references/review.en.md) and canonical finding-scoped correction route. Executor does not self-accept. Preserve the Activity's shared FindingsRegister, permitted windows and accepted closures; selecting this entry does not reset them or change the agreed graph. Apply the [decision policy](../../language/policies/DECISION-POLICY.en.md) to material outcomes, effects and actual continuations.

Preserve Results, Evidence and decisions through the established Task owner and the [Activity handoff contract](../../internal/skills/twill-activity/SKILL.md#5-preserve-and-transfer). Complete the assigned step, confirm handoff/release, then send only the authorized addressed notice and stop until reassigned. Apply the [delivery policy](../../language/policies/DELIVERY.en.md); distinguish actual delivery and recipient notification from intention or acknowledgement. This entry grants no extra mutation, restart, messaging or agent-creation authority.
