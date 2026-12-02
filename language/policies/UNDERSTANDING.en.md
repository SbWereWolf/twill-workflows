# Mandatory understanding and factual basis — all Task Goals

This is a shared **Task Goal / Composition Skill** policy, not another Twill ActivityType, Phase, authority role or service. Every public Goal Skill applies it during intake and the existing Preparation/DoR work.

## U01 — Establish the intended gap before dependent work

Identify the desired Result (TO-BE), the relevant starting situation (AS-IS), the difference to be closed, and the limits of authorized work. These may concern knowledge rather than software changes: an orientation Task changes an incomplete understanding into a verified map, not the repository itself. A verification Task closes an evidence gap, not necessarily a product defect.

Use supplied material as input, not as unquestionable truth. Check completeness, consistency and factual support. Do not begin work that depends on a material unresolved discrepancy. Record its competing statements and observations and ask Customer through the established task channel for the needed clarification/decision; an available question tool is preferable for a real decision, but a normal addressed message is sufficient. No new Twill server is needed.

Do not require a research answer or root cause before admitting the research/diagnostic Activity that must obtain it. Understand the bounded question, current observations, desired knowledge and permitted uncertainty. An unknown may be the explicit object of the Task; it must not secretly serve as a factual premise. Reading evidence and requesting clarification are allowed while resolving an unmet gate; they do not authorize implementation, migration or other dependent effects.

## U02 — Customer statements are not empirical evidence

Classify each material statement as a desired outcome/constraint decision, a factual claim, an inference, or an unresolved question. A Customer can make an honest factual mistake. Confirmation or repetition of a claim does not independently verify it. Priority, desired scope and acceptance decisions belong to Customer; they are not facts to be measured. Feasibility, installed versions, actual capabilities, historical outcomes, data volumes and current configuration are factual claims even when included in a request for TO-BE.

For **every factual claim used as a basis** of TO-BE or AS-IS, independently inspect primary sources or observe an existing capability. Do not rely on an assistant summary, this conversation, vendor marketing or Customer assertion alone. Source authority and applicability to the exact object/version must be examined; two copies of one assertion are not two independent observations. Do not promise a universal number of sources.

## U03 — Verify without writing new code

Use reads of existing source/data/configuration/records, current authoritative external sources, or authorized invocations of existing programs/tests/queries and inspection of their actual outputs. Simple existing diagnostic commands with ordinary arguments are allowed. Do not write new probe scripts, inline Python/JavaScript/shell programs, test implementations, instrumented patches, prototype services or replacement configurations to establish these baseline facts. Do not alter the subject to make a claim true. Respect permissions and side-effect boundaries of existing commands; 'diagnostic' is not permission to change production.

Writing the factual ledger, source references and task records is documentation, not product/probe coding. Actual new implementation or tests may be produced later if they are the assigned subject Result, after the relevant Twill gates; they must not retroactively masquerade as pre-existing factual evidence.

If a necessary fact cannot be established with available evidence and existing means, mark it unresolved. Identify what source, access or observation is missing; clarify the resulting contract boundary with Customer. Do not fabricate a result, repeat an unproductive request indefinitely or silently write code to circumvent this rule.

## U04 — Reuse verified task results, not bare assurances

A fact already **recorded as verified in this Task** by a previous Executor can be reused with its identified ResultRevision, source/method, observation, decision and applicability conditions. Resolve the record and its evidence, check it still refers to the relevant versions/environment, and record reuse. This is not an instruction to rerun every valid check.

A customer's document, a former assistant's summary, 'accepted' in a filename, a digest without accessible bytes or an unregistered claim of checking is not that record. Newly provided records from elsewhere are candidates for inspection, not automatic verified Task state. When inputs have materially changed, recheck the affected claims using U03; retain history and do not silently use stale evidence.

## U05 — Record the basis and contradictions

Use [the understanding record](../records/understanding.template.json), or equivalent complete task materials. For each relied-upon fact record ID, claim, source locator/revision, verification method, actual observation, evidence reference, verifier, applicability and status. Keep unverified claims visibly separate. Link every gap premise and criterion to its factual basis or normative decision.

If observation contradicts a Customer claim, preserve both and notify the Customer. A normative change of goal does not change the observed fact. Do not continue dependent work until the contradiction's relevance and intended goal are resolved and recorded. Independent checking means evidence independent of the assertion; it does not falsely imply another AI or different human performed it.

## U06 — Refine just in time without making up history

Every Activity still uses Twill Preparation and Execution. Before its execution, concretize its actual gates from verified current inputs and the goal binding. Accepted incoming results may satisfy prerequisites; their existence does not bypass current DoR. Later evidence can refine unstarted work, not silently change frozen obligations. Do not force named TO-BE/AS-IS Activities merely to recreate evidence already supplied and verified; do not omit the actual understanding/verification just because a route contains one subject Activity.

No implementation proceeds on Customer assertion alone. No nominally successful gate substitutes for a missing, contradicted or stale material fact.

## Mandatory disposition for material factual conclusions

Apply [DC01–DC03](../decisions/INDEX.en.md) and the [closed-decision policy](DECISION-POLICY.en.md). A fact or difference marked `contradicted` or `undetermined` must have an authorized follow-up decision (verify allowed existing source, request a Customer decision, or stop dependent work with recorded missing basis). Merely noting the discrepancy does not close the Task gate. Previously verified Task evidence is reused only when applicable to the exact current version. No code-writing diagnostic exception is introduced.
