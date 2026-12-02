---
name: twill-publish-version
description: "Publish a verified repository commit as an installable library, application or tool version using its existing package manager or release tool. Use for publication of ready source, not development, installation into a target environment or deployment."
compatibility: "Requires the Twill bundle, a verified source commit, an existing release channel/tool and assigned Executor/Reviewer. No additional Twill service or custom publisher required."
disable-model-invocation: false
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../language/LANGUAGE-MANIFEST.json"
  version: "1.0.0"
  layer: "task-goal"
---

# Publish a ready version

**Goal:** Make the verified repository commit available for installation as the agreed version through the intended publication channel.

Read the [Twill language entry](../../language/README.en.md), [workflow](workflow.json), [Goal binding](binding.en.md) and [composition policy](../../language/policies/COMPOSITION.en.md). Select this public Goal; the internal publication method is an explicit dependency of this composition, never an independently selected Goal. Use the existing [twill-activity](../../internal/skills/twill-activity/SKILL.md) Preparation/Execution operations, [decision policy](../../language/policies/DECISION-POLICY.en.md) and [delivery policy](../../language/policies/DELIVERY.en.md). Do not start the code-development route.

## Inputs and preparation

Resolve the repository and exact verified commit with its applicable acceptance, requested version, native release tool, channel and intended consumer access. Apply [factual understanding](../../language/policies/UNDERSTANDING.en.md) **without writing new code**: inspect existing release configuration/commands and reuse applicable accepted product results. A tag may locate the commit; the tag alone is not proof of product acceptance or successful publication.

Use Git to establish that the packaging source is the intended commit and its source checkout is clean, including untracked publishable files. Reuse that observation while no relevant change occurs; do not add recurring all-file hashing or duplicate tests. Dirty or different source is an input discrepancy: preserve it and resolve the intended source, rather than reset, stash or silently publish it. No arbitrary latest-HEAD substitution.

Let the package manager or equivalent release tool own version encoding, metadata format, build and publication commands. Agree the native package identity, version, dependencies, supported runtime and destination with the Reviewer in **Preparation Inspection**. Use its documented convention for an existing tag, generated metadata or an explicit version field; no mandatory tag or second version registry. Check a proposed number against actual compatibility and occupied channel versions. Do not select a new number silently.

If native tooling requires a version-field edit or a release commit/tag, include only that release bookkeeping in the agreed preparation and actual permissions. Record the verified product commit and any metadata-only release commit. Such bookkeeping does not authorize source/dependency changes or new product features. A necessary substantive change goes back to its owner instead of being hidden in packaging. Do not require retesting unchanged product code merely because a version is encoded.

Preparation DoD is the agreed metadata and executable publication/acquisition plan, including authority for its real effects. Preparation acceptance is the metadata review; do not add another approval for the same unchanged decision.

## Execution and publication

Read the composed [publication subject](../../internal/skills/twill-publication/SKILL.md) for the current operation with the Goal-specific [binding](binding.en.md). Its accepted candidate is obtained by the native packaging transformation of the verified commit, not by requiring a previously published package or repeating development.

Build using the repository's existing release command and its ordinary required checks. Record the source commit, agreed version and produced artifact reference using normal Git/tool metadata. Do not invent an extra exhaustive source/archive comparison, custom installer, build framework or universal digest requirement. Channel-native integrity/provenance checks remain applicable.

Publish with the authorized native operation. Successful build or upload alone does not establish an installable version. Retain the actual tool response and its version/location.

- **Version already present:** inspect its native identity/provenance. If it is the requested existing release, continue consumer verification without uploading again. If it differs or cannot be identified, report the conflict and resolve it with the Customer. Do not overwrite, delete or automatically bump the version.
- **Command failed or reply lost:** inspect the channel before retrying. For example, an archive may exist while its catalogue entry is missing. Use the native tool's supported continuation when available and authorized; otherwise report the exact remaining operation. Do not fabricate atomic publication, blindly repeat uncertain writes or roll back unrelated releases.

## Independent result inspection and delivery

In **Execution Inspection**, the Reviewer checks the actually published version through the intended consumer interface: resolve the exact version and retrieve it using the ordinary package manager/release tool. Inspect native metadata and required packaging contents as needed to establish that it is the agreed release and obtainable for installation. Prefer the one real acquisition over repeated executor-command replay or a new test campaign. A public-channel claim requires that channel's observation; local fixtures prove only their own protocol.

Acquisition may use an authorized disposable Task area. It does not update a real consumer, run package lifecycle hooks or execute the application unless that behavior was explicitly required. For an application/tool without a package manager, use its existing installer/download channel and native version format instead. Missing access means the corresponding availability is unconfirmed, not successful.

No second metadata approval or separate delivery Activity is needed when the same result already satisfies the agreed contract. Correct substantiated publication findings through the current Twill operation; do not self-accept.

Deliver the version, source commit, channel/install reference and concise actual outcome to the Customer with the accepted publication record. **Done means the agreed version is available for installation.** Deployment, live-environment upgrades, repeated product tests and further optimization are excluded. Report local, private and public channel scope truthfully. Preserve installed/published releases and use host cleanup rules for disposable Task artifacts.
