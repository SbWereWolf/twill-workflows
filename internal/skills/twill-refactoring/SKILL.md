---
name: twill-refactoring
description: "Inspect the changed GREEN code and relevant dependencies for justified structural improvement; perform one coherent behavior-preserving transformation or substantiate an unchanged result. Use only for an assigned refactoring Activity under twill-activity."
compatibility: "Requires the bundled twill-activity 2.0.0, assigned Role, identified GREEN source and preservation inputs. Operator-configured automated evidence is mandatory when an applicable configured analyzer is available. Missing required evidence blocks structural acceptance; source inspection remains necessary for semantic consequences."
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../../language/LANGUAGE-MANIFEST.json"
  version: "1.3.0"
  layer: "subject"
  source-template: "A06"
disable-model-invocation: true
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../../language/README.en.md), [pinned manifest](../../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings, source precedence and required policies; this skill cannot redefine them.

# Behavior-preserving structural improvement

Obtain a better supported structure, not merely an unchanged pass. **Assessment is mandatory; editing is conditional on a supported opportunity.** Green tests establish a behavior baseline, not good structure. Shared parsing alone does not establish that coupling, responsibilities and change locality are sound.

This subject method supplies Result and Method. [twill-activity](../twill-activity/SKILL.md) applies the canonical two-Phase WorkProtocol, Admission, Inspection, Findings, Remediation, Acceptance and Handoff. Read [subject binding](../../references/subject-binding.en.md), [contract](references/contract.en.md), [structural method](references/assessment.en.md) and [tool-driven evidence method](references/tool-driven-evidence.en.md). Read the [operator-owned analyzer catalogue](../../../tooling/README.en.md) and [metric-to-decision rules](../../../tooling/INTERPRETATION.en.md). [DC29](../../../language/decisions/INDEX.en.md#dc29) closes the material decisions. Neither an Executor assessment nor a successful validator substitutes for Reviewer Acceptance.

## Scope, plan and attempt

Inspect the Task's changed code, its direct callers/callees and dependencies necessary to explain responsibilities and effects. Record this boundary. Do not audit the whole repository. Each applicable structural concern must cite code and a concrete consequence: coupled change, mixed responsibility, hidden effect, hard-to-test dependency, repeated rule, or unnecessary conceptual load. Function length or a metric alone is not a defect.

During Preparation, produce the baseline assessment, candidate dispositions, one selected hypothesis (when supported), predeclared benefit criterion and preservation method. Check SMAR; no compulsory T. During Execution reuse that assessment when its source and conditions remain applicable: do not redo it for paperwork. Complete a justified observation before changing code; never hide missing Evidence as no opportunity.

One attempt means **one admitted structural objective with its baseline, boundary and benefit criterion**. Necessary incremental edits, several commits and focused checks are parts of that objective, not new attempts. Choose no second hypothesis after failure; no rebranding through Remediation, reassignment or a renamed Activity. Before Submission, local corrections of the same transformation are allowed within Work; after Submission, only the authorized Finding-scoped correction applies. Once the candidate has been finally classified as failed, restore; do not reopen it to shop for another benefit.

## Questions: record ID, exact question, sources and conclusion

| ID / question | Applicability and sources | Required answer / unknown action | Serves |
|---|---|---|---|
| <a id="A06-Q1"></a>**A06-Q1** — What do the nine structural checks show in the changed code and its necessary dependencies? | All outcomes; actual source, diff, callers and configurations | Bounded map, all nine assessments, concrete consequences and candidates. Unknown rows require permitted observations, not skipping. | A06-R1, A06-M3 |
| <a id="A06-Q2"></a>**A06-Q2** — Which one bounded transformation addresses a supported problem, or why is none warranted? | After assessment; candidate dispositions and Task constraints | Hypothesis, predeclared benefit/failure criterion, scope and trade-offs; each rejected candidate has specific grounds. No-opportunity is not inferred from GREEN or tool absence. | A06-R1, A06-R2, A06-M1 |
| <a id="A06-Q3"></a>**A06-Q3** — For a quantitative claim, how are workload, environment, uncertainty and the observed difference controlled? | Only quantitative/combined claims; actual measurement capability | Units, protocol, estimator, uncertainty and difference criterion. If unsupported, do not promise quantitative gain. Qualitative structural improvement does not require timing proof. | A06-R2, A06-M2 |
| <a id="A06-Q4"></a>**A06-Q4** — Which exact effective source is delivered after improvement, no opportunity, or failed attempt? | Every branch; candidate/baseline snapshots, actual restoration | Resolvable selected revision and branch Evidence. A failed candidate is not an effective result. Unknown recovery means no successful completion. | A06-R4, A06-M1 |
| <a id="A06-Q5"></a>**A06-Q5** — Are the required behavior, verification expectations and affected boundaries preserved on that source? | Original tests, interfaces, observable errors/effects and revisions | Applicable preservation Evidence and its limits. Missing coverage is not a pass; obtain only authorized checks or record the unmet prerequisite. | A06-R3, A06-M3 |

## Subject WorkSteps

<a id="A06-W1"></a>
### A06-W1 — Inspect structure and identify consequential problems

**Entry:** Assigned Preparation Work, or Execution Admission with reusable assessment.

**Inputs:** GREEN revision, Task delta, requirements, design, original checks, immediate callers/dependencies, and the Harness-selected batch analyzer Evidence and pinned operator profile.

**Action:** Require the Harness-controlled analyzer Evidence package selected by the operator profile; check revision, scope and coverage before reading code. If required provider evidence is unavailable, record its exact gap as `undetermined` rather than substituting a manual numeric estimate. Then resolve cited sources only for material semantic questions. Map responsibilities, data flow and dependency direction. Evaluate all nine dimensions in the structural method. Cite exact locations and an observable consequence for each concern; document reasoned inapplicability. Reuse a current recorded assessment; only update affected observations. Do not change the product during this assessment.

**Output:** Bounded structural assessment, operator-pinned tool-run receipt (including failed/absent tools), candidate list and explicit Evidence gaps. The nine dimensions remain obligatory even when numerical results are complete.

**Verification:** A06-V1 checks applicability, source support and consequences, not only populated fields.

**Step completion:** Each dimension is supported or explicitly undetermined. A materially undetermined assessment is incomplete for choosing no opportunity.

**Continuation:** Resolve permitted missing observations; if an applicable required analyzer or coverage proof remains unavailable, keep the corresponding evidence `undetermined` and the dependent decision unconfirmed through existing Twill authority. Run independent available tools; no automatic manual substitute. Otherwise W2. No direct W1-to-skip shortcut.

**Serves:** A06-R1, A06-M3.

<a id="A06-W2"></a>
### A06-W2 — Evaluate candidates and establish one comparison contract

**Entry:** W1 supported; preservation capability identified.

**Inputs:** Assessment, concrete candidates, Scope, tests, baseline and the operator-pinned analyzer/metric report (with availability and coverage).

**Action:** Evaluate maintenance benefit, coupling/change locality, preservation feasibility and risks. Reject cosmetic fragmentation/speculative frameworks. Select one coherent, actionable objective if present; record dispositions of other candidates without trying them. State before/after structural acceptance and failure criteria and the baseline to restore. If none is justified, substantiate why each relevant candidate is unnecessary, outside the admitted boundary, or counterproductive. Missing knowledge/safety evidence is not evidence that no opportunity exists. Submit the immediate plan for the existing Preparation review; do not self-admit execution.

**Output:** One proposed hypothesis with fixed criterion and preservation plan, or evidence-backed unchanged grounds; SMARFit.

**Verification:** A06-V1/A06-V2; Reviewer independently checks provider-native Evidence, applicability, analyzer failure and any machine recommendations before examining semantic sources. Reviewer challenges unsupported skip and checks benefit is not merely more files/interfaces. For numeric claims use the declared 3% protocol.

**Step completion:** The applicable Preparation decision exists and execution gates are satisfied before any transformation.

**Continuation:** Admitted hypothesis → W3; admitted no-opportunity result → W5 with unchanged source; insufficient Evidence → Twill unmet-condition route, not skip.

**Serves:** A06-R1, A06-R2, A06-M1, A06-M2, A06-M3.

<a id="A06-W3"></a>
### A06-W3 — Perform one coherent incremental transformation

**Entry:** Execution Admission and accepted W2 hypothesis; attempt not previously consumed.

**Inputs:** Baseline snapshot, preservation checks, selected objective and boundaries.

**Action:** Make small related transformations such as Extract Function, move a responsibility, isolate a dependency or separate pure calculation from effects. Re-run affected original behavior checks between meaningful edits. Multiple edits may implement this same objective. Keep public interfaces, observable errors, effect ordering and compatible data behavior stable. Do not select another candidate to salvage a failed hypothesis; do not introduce a generic framework.

**Output:** Candidate revision, actual diff and one-hypothesis change history.

**Verification:** Every change causally serves the admitted structural objective. Original expectations remain intact. Unauthorized new behavior is not justified by cleaner code.

**Step completion:** Candidate and the performed transformation are identifiable, or the attempt failure is recorded.

**Continuation:** W4; an unavailable/failed preservation check cannot be silently counted as GREEN.

**Serves:** A06-R2, A06-R3, A06-M1, A06-M3.

<a id="A06-W4"></a>
### A06-W4 — Verify behavior and structural benefit independently

**Entry:** One candidate produced.

**Inputs:** Candidate/baseline, unchanged expectation revisions, predeclared criterion, comparable source boundaries, Harness-collected before/after analyzer reports for the same required operator profile.

**Action:** Require the actual post-change Harness batch; check mandatory analyzer coverage, versions, rules/configuration, source identity and raw evidence before interpreting numeric changes. Keep failed/unavailable requirements explicit as `undetermined`, while retaining results from successful independent tools. Run the agreed preservation checks and inspect affected interfaces/effects. Compare concrete responsibilities, dependency edges, change sites, control flow or duplicated rules against the SAME baseline criterion. Inspect whole affected boundary so extracted helpers cannot hide complexity/coupling elsewhere. Document trade-offs. Benefit and preservation are separate decisions. Do not claim quantitative gain from a qualitative change.

**Output:** Before/after comparable provider metrics, detected violations, missing measurement inventory, semantic structural comparison and actual preservation observations with limits.

**Verification:** A06-V2/A06-V3. A green test set alone is not benefit; an improved structural metric alone is not preserved behavior. Additional indirection without concrete gain is failure of the benefit claim.

**Step completion:** Benefit is confirmed/refuted/undetermined, and preservation is independently confirmed/refuted/undetermined.

**Continuation:** Both confirmed → W5 candidate. Refuted/undetermined benefit or preservation at the attempt decision → W5 restoration; no alternative experiment. Do not modify criteria after observing results.

**Serves:** A06-R2, A06-R3, A06-M2, A06-M3.

<a id="A06-W5"></a>
### A06-W5 — Select a verified effective source or report an unmet obligation

**Entry:** Reviewed no-opportunity grounds or evaluated attempt.

**Inputs:** Identified revisions and actual evidence.

**Action:** Select the supported candidate only when benefit and preservation are established. For no opportunity preserve the exact baseline. For failed/undetermined attempt restore the agreed baseline, read back and verify the selected source and applicable original checks. Record unachieved ideas as DeferredProposals, not new work. A successful restore is successful fallback, not successful improvement.

**Output:** Effective-source selection with disposition and proof, or a precise restoration failure.

**Verification:** A06-V4; no mutated tests, missing baseline or silently retained failed candidate.

**Step completion:** Exactly one applicable GREEN source identified; otherwise completion is withheld.

**Continuation:** W6 when effective source is established. Otherwise record unmet obligation and use the existing Twill decision/authority; no pretend skip.

**Serves:** A06-R3, A06-R4, A06-M1.

<a id="A06-W6"></a>
### A06-W6 — Present Result for the existing review boundary

**Entry:** W5 source established.

**Inputs:** Assessment, candidate dispositions, hypothesis/history if attempted, operator-run tool receipt and primary reports, comparison and preservation/restore Evidence.

**Action:** Assemble A06-O1 with the applicable DC29 outcome, exact operator profile, raw analyzer statuses and comparable measurements (or named gaps), actual action and recorded grounds. Include exact question text with answers. The Reviewer independently inspects source and negative grounds as well as success claims. Do not sign on its behalf. Reuse prior assessment/evidence where applicable; no additional full review or new FindingsWindow.

**Output:** Versioned effective source and complete reviewable subject Result.

**Verification:** A06-V1–V4. Reviewer can reject a no-opportunity claim when a specific in-scope improvement is supported; optional preferences without such a problem do not block Acceptance.

**Step completion:** Assigned subject work is submitted with no unsupported improvement/no-opportunity claim.

**Continuation:** Return to twill-activity for the assigned operation and Handoff. The Task Goal chooses subsequent work and mandatory delivery.

**Serves:** A06-R1, A06-R2, A06-R3, A06-R4, A06-M4.

## Use the evidence, not a shortcut

Read [examples](references/examples.en.md) for monolith, dependency, duplication, legitimate unchanged and failed-candidate cases. Use [assessment record](assets/structural-assessment.template.json) only as packaging, not as proof. Validators cannot decide arbitrary maintainability or invent Reviewer authority. Do not load evaluation answer keys during subject Work.
