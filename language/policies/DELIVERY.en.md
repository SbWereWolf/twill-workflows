# Mandatory Task Result delivery

This policy belongs to every public **Task Goal / Composition Skill**. It is not a new Phase, a mandatory extra Subject Activity, or a synonym for release publication. The Twill WorkProtocol and its role boundaries remain unchanged.

## D01 — Establish a deliverable destination before dependent work

Record the expected Result, its intended recipient, target location/state, authority to place it, verification method and notification channel in Task materials. The Customer may designate a path, branch, machine, service recipient or other destination at creation, or the destination may be resolved during work through the authorized Task mechanism. Do not invent Customer consent. Resolve the means of transfer before work that depends on them; never knowingly create an undeliverable result.

An in-progress target choice may be clarified without changing the accepted Goal or weakening DoD. Material changes of scope or authorization still require the established decision. A delivery location is an input, not a new speculative research Activity.

## D02 — Deliver the actual Result, not only a completion claim

| Result form | Required placement/effect | Required observation |
|---|---|---|
| Version-controlled file/change | Put the identified change into the Customer-designated repository/branch/path through its existing owner; a private feature branch is enough only when that is the designated target | Resolve the target revision and read the actual files or target-owner receipt; compare the delivered identity with the accepted result |
| File not under version control | Create/update the specified destination file or send the actual artifact through the agreed channel | Read the destination back and verify identity/content and required accessibility; a scratch copy elsewhere is not delivery |
| Remote file/object | Apply to the actual specified remote target using available authorized tools | Remote readback, fetch, object version or authoritative transfer receipt; a similarly named local file is not remote delivery |
| Service/work performed | Perform the contracted action and deliver a report to the Customer containing outcome, relevant observations and residual obligations | Check the actual requested service effect and report placement/notification; process alive, an attempted action or an unsent report alone is insufficient |
| Other or mixed Result | Enumerate all required deliverables and their target predicates in the Task Contract | Verify each required item; partial delivery must remain partial |

Use the existing managed integration/delivery mechanism in ERP/Poise when applicable. Ordinary task files, readback and addressed messages are valid for an independent Task; no new Twill service is required. Do not repeat integration or copy a result again when its accepted final step already placed it at the designated target: reuse applicable target Evidence.

## D03 — Delivery is mandatory; product publication/adoption are optional only when not requested

Every Task must deliver its own Result. `publish=false` and `adopt=false` mean no optional release publication or deployment; they never mean 'do not deliver'. For code work, integration into the designated target can fulfill placement. For a report-only Task, delivering that report can fulfill placement. Do not force reports, documentation, tests, service reports or Task specifications through a code merge or release pipeline.

The default code route remains A01–A08; A09/A10 are chosen at Task creation. Its final result is not complete until required placement and Customer notification are evidenced. Requested publication/adoption must also succeed, rather than being replaced by an emailed failure report.

## D04 — Record proof and notify

Use the ordinary **Handoff** with result/input identities, applicable Evidence, actual decisions and permitted continuation. Attach or reference a [delivery record](../records/delivery-record.template.json) containing the designated target(s), actual target observation(s), report when service work is involved, and addressed notification evidence. A task-relative file entry is a real record, not an invented remote API receipt.

Save and read back the Result and its delivery record. Notify the Customer/authorized recipient through the agreed channel with its location, disposition and relevant next action. Sending a notification is distinct from drafting it, and distinct from recipient acknowledgement. Do not require acknowledgement unless the Contract requires it. A question tool may be used for a real unresolved decision; a normal addressed message remains valid. Notification is part of Handoff, not prohibited informal coordination.

For external effects with an uncertain response, inspect actual state before repeating an action. Do not deliver a stale revision or duplicate an already completed effect merely because the acknowledgement was lost. Existing permissions and irreversible-action rules still apply.

## D05 — Separate task success from delivery of a report of failure

Task completion requires the Goal's original predicates and Activity decisions **and** `delivery_target_resolved`, `delivery_result_verified_at_target`, `delivery_notification_sent`, `delivery_evidence_recorded`. These predicates summarize observations; they are not independent proofs.

A warranted negative conformance report can successfully complete an assessment Task. Sending a failure report about an uncompleted migration or recovery communicates the outcome but does not fulfill the requested state change. Record delivered-but-not-accepted results honestly. Intermediate Activity Acceptance, empty Findings, a local receipt or an Executor's 'done' do not replace final delivery.

## Execution boundary

The four delivery predicates are closing conditions of the existing Task, not four extra Activities, an automatic new review round, a second FindingsRegister or permission to change accepted criteria. Mechanical checkers validate record structure; semantic decisions and actual placement require their own Evidence. Do not infer a remote host, receiver reading, independent Reviewer or notification receipt from local JSON alone.

## Material delivery conclusions

Apply [DC20–DC24](../decisions/INDEX.en.md) from the [decision policy](DECISION-POLICY.en.md). An unknown destination, mismatching ResultRevision, unsent notice or uncertain external effect has a specific required action or recorded blocked continuation. `delivered` cannot be inferred from an intended write, draft message, or status report about an unachieved state-change Goal.
