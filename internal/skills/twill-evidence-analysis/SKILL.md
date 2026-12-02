---
name: twill-evidence-analysis
description: "Answer bounded research questions from identified evidence, distinguishing observation, inference, alternatives and uncertainty. Internal subject method; load only through an assigned Task Goal Skill, not as an automatically discovered Task choice."
compatibility: "Uses internal twill-activity 2.0.0, actual Task assignments and accessible subject inputs. Task files and addressed notifications are sufficient for independently managed work."
metadata:
  twill-language: "2.0.0"
  twill-language-binding: "language-binding.json"
  twill-language-manifest: "../../../language/LANGUAGE-MANIFEST.json"
  version: "1.2.0"
  layer: "subject"
disable-model-invocation: true
---

**Normative Twill language 2.0.0:** [entry and reading contract](../../../language/README.en.md), [pinned manifest](../../../language/LANGUAGE-MANIFEST.json). Use its canonical meanings, source precedence and required policies; this skill cannot redefine them.

# twill-evidence-analysis

This internal Subject Activity Skill defines **what Result to obtain and how**, not another WorkProtocol. Read the selected Goal Skill's binding first. A composition may select a bounded result segment or bind accepted external inputs; it must not fabricate prerequisite Evidence or weaken Twill. Lifecycle and role authority remain in [twill-activity](../twill-activity/SKILL.md). Use the [subject clauses](references/contract.en.md) and [descriptor](subject.json) for the immediate Contract.

## Goal and Result

**Goal:** Answer bounded research questions from identified evidence, distinguishing observation, inference, alternatives and uncertainty.

**Result:** Evidence dossier and/or reconciled research report as selected by the Goal Contract, with source-bound claims and qualified recommendations.

**Inputs:** Research questions, scope and relevant source/time boundaries; Accessible primary sources or an accepted evidence dossier; Permitted collection/analysis methods and explicit completeness/uncertainty criteria.

**Boundary:** Collection and analysis may be separate Activity instances when their accepted boundary is required by the Task Goal. This is selected by the composition, not a route chosen by this subject.

## Questions with outputs

Record the question ID **and text**, concise answer/applicability and source references. These are evidence acquisition aids, not a recurring Customer interview.

| ID / question | Source | Record | Unknown/contradiction |
| --- | --- | --- | --- |
| N02-Q1 — What question is answered and which sources could refute an answer? | Task and primary sources | question/source map | Identify missing source class or unresolved scope. |
| N02-Q2 — What is the sampling and coverage boundary? | collection Contract | collection provenance | No unqualified generalization outside the observed population. |
| N02-Q3 — Which alternative fits the same observations? | facts and actual competing explanations | counterevidence table | State unresolved alternatives when discrimination is unavailable. |
| N02-Q4 — Does the final conclusion reflect all confirmation outcomes? | observations and claim revisions | reconciliation table | Revise the unaccepted report; do not rewrite accepted evidence. |

## Subject WorkSteps

<a id="N02-W1"></a>
### N02-W1 — Bind questions and evidence scope

**Entry:** Applicable Execution Admission and accepted subject plan; preceding selected WorkStep complete.

**Inputs:** Goal, source classes, accepted dossier if supplied.

**Method:** Resolve criteria, time/window and relevant source identities; distinguish collection-only from analysis-only obligations in the supplied binding.

**Required Result:** bounded question and provenance map.

**Verification / Evidence:** Each question has an evidence route and explicit completion condition.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** No substantive research outside accepted Scope.

<a id="N02-W2"></a>
### N02-W2 — Collect and identify

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** authorized source/collection methods.

**Method:** Fetch only relevant primary material; retain locators and reproducible extraction records. Reuse accepted evidence rather than recollecting it without cause.

**Required Result:** source inventory and facts.

**Verification / Evidence:** Check source accessibility, parse failures and actual coverage.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Collection-only Result may end after W3 when its full DoD is met.

<a id="N02-W3"></a>
### N02-W3 — Qualify the dossier

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** collected observations.

**Method:** Separate observed facts, stated assumptions and missing inputs; record relevant identity and limitations without deriving unsupported conclusions.

**Required Result:** identified evidence dossier.

**Verification / Evidence:** Mechanical reference checks plus semantic fidelity to sources.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** If required, return dossier for Twill Acceptance before analytical work.

<a id="N02-W4"></a>
### N02-W4 — Analyze the accepted inputs

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** accepted dossier or current contracted evidence; procedure.

**Method:** Compute or reason through the declared method, mapping claim IDs to inputs and assumptions; preserve actual calculations or concise inference grounds.

**Required Result:** draft analysis and claims.

**Verification / Evidence:** Reproduce calculations and examine claim-to-source support.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Draft remains unaccepted.

<a id="N02-W5"></a>
### N02-W5 — Challenge and reconcile

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** draft claims; counterexample strategy.

**Method:** Seek distinguishing counterevidence and plausible alternatives in scope; mark claims confirmed, refuted or unresolved and update recommendations consistently.

**Required Result:** reconciled claims and alternative table.

**Verification / Evidence:** Contradictory observations cannot coexist with unrevised positive assertions.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** No new data-collection scope is inferred.

<a id="N02-W6"></a>
### N02-W6 — Deliver bounded conclusion

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** dossier, reconciled report.

**Method:** Package answers, provenance, limits and next proposals. State whether required coverage was completed independently of the truth of a preferred hypothesis.

**Required Result:** versioned research Result.

**Verification / Evidence:** All original questions accounted for and evidence applicable.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Return to assigned Twill operation.

No assigned Operation is completed merely by describing this algorithm. Produce its real subject output and return it to the existing Twill operation boundary. Do not assign the next Activity or accept your own work.

## Decision closure for every material subject Result

Apply the [shared subject binding](../../references/subject-binding.en.md) and [closed decision policy](../../../language/policies/DECISION-POLICY.en.md). Every selected WorkStep/question yields an actual assessment of the original obligation, identified Evidence or its absence, a closed outcome (DC05 plus the subject-specific class from [coverage](../../../catalogue/decision-coverage.json)), and an Executor-authorized action or recorded blocked dependency. Reviewer must independently evaluate the submitted Result under its assigned Twill Operation; detection and disclosure alone do not satisfy a violated preservation obligation. Do not invent new Workflow branches or subject activity results.
