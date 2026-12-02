# Work binding: task materials and notification

This is a binding of existing Twill operations, not an additional Phase, approval ceremony, workflow engine, or Role.
Resolve it once from the assignment and repository rules **before subject Work**; reuse the decision on resume.

## Ordinary task-files binding

For a task not owned by a mandatory workflow backend, the supplied task root, files and an available communication channel are sufficient mechanisms. The current Customer assignment authorizes use of this binding. A separate Twill service, API, daemon, database or special receipt format is not required.

Identify in the existing task context (no extra required file): task root; assignment and roles; current state/criteria; where result/evidence/decisions are written; intended next recipient; notification channel. Check that the directory is writable/readable and that the recipient can obtain the proposed output. Do not manufacture a test message or require a new approval merely to confirm an available channel.

An agent assigned the operation may write the corresponding task record as a clerical action. This does not grant it another Role's substantive decisions. Admission is the attributable record that applicable DoR checks succeeded under the existing assignment. Freeze is the preserved identified revision with the no-edit rule. Acceptance is the assigned Reviewer's actual criterion decision, not a service-generated seal. Recording a fact means saving it, reading it back and linking its inputs, actor and grounds. A deterministic script is optional, not a prerequisite.

A permitted record can be `recorded` after that write/readback; `registration_receipt_ref` may resolve to the saved record/evidence of the recording. Do not invent a backend receipt. The record is not self-authenticating: its authority comes from the assignment and actual attributed operation, not its SHA or status field. A proposed decision still awaiting its decision maker remains `proposed`.

## Complete the Handoff

1. Finish the assigned work; preserve identifiable result, criteria, Evidence and **closed-outcome decisions for every material conclusion** (or an exact pending authorized decision) in task materials. Apply the [decision policy](policies/DECISION-POLICY.en.md).
2. Write the Handoff for the designated recipient with the required references and continuation. Read it back and check the references.
3. Notify that recipient using the actual channel: a user message, a target-role message, or an available question/approval tool when an actual decision or acknowledgment is needed. Include the Handoff location and the requested next Operation. This notification **is part of Handoff**, not prohibited off-process conversation.
4. End the sending operation. A queued message is sent, not proof that the recipient has read it. A draft message is not sent. Do not require a second acknowledgment on every transfer unless the agreed gate requires one.
5. The recipient reads the preserved version and resumes its assigned Operation. Sending to Customer does not silently make Customer the Reviewer; request routing or an explicitly attributed decision.

Use one factual record plus the notification; do not paste the whole history. Notification can carry a decision if the real decision maker made it and it is captured in task materials. Direct private debate that bypasses these materials, changes obligations, or invents review rounds remains forbidden.

Use an interactive question tool if available and appropriate; an ordinary addressed message is a valid channel. Never claim to have used a tool unavailable in this environment. Needing a genuine review/CustomerDecision can require waiting; the absence of a special Twill API cannot.

## Existing managed-task binding

If the repository's selected backend owns this Task, its acquisition, allowed paths, submission, release and registration rules remain mandatory. Use the actual configured owner; do not create a competing file-state copy or bypass ownership with chat. The checked ERP snapshot requires public ownership/release for Poise-managed Tasks. If that route fails, apply its documented recovery, not a hidden fallback.

The files binding is the ordinary mechanism for independent tasks, not an automatic escape from an already-managed task's rules. Binding selection happens before substantive work and must not silently change midway.

## What can actually prevent entry

Missing required input, absent reviewer/recipient, unavailable necessary subject tool, contradictory task authority, or genuinely unwritable/untransmittable result must be resolved at intake using the available task/user channel. Record the exact missing item; do not start work whose required delivery cannot be completed. Do not rebrand a present filesystem/message route as missing infrastructure.

This skill coordinates an instruction-following process. Files alone do not isolate concurrent writers, authenticate people cryptographically or spawn independent agents. State those properties accurately without withholding real file-based decisions merely because there is no platform receipt.
