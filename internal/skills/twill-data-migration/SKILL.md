---
name: twill-data-migration
description: "Move or transform an identified data population into an authorized target while proving the declared integrity and completeness properties. Internal subject method; load only through an assigned Task Goal Skill, not as an automatically discovered Task choice."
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

# twill-data-migration

This internal Subject Activity Skill defines **what Result to obtain and how**, not another WorkProtocol. Read the selected Goal Skill's binding first. A composition may select a bounded result segment or bind accepted external inputs; it must not fabricate prerequisite Evidence or weaken Twill. Lifecycle and role authority remain in [twill-activity](../twill-activity/SKILL.md). Use the [subject clauses](references/contract.en.md) and [descriptor](subject.json) for the immediate Contract.

## Goal and Result

**Goal:** Move or transform an identified data population into an authorized target while proving the declared integrity and completeness properties.

**Result:** Migration manifest, mapping/version, execution/checkpoints, source-target reconciliation, actual cutover status and unresolved exceptions.

**Inputs:** Authorized source/target and exact population boundary; Approved transformation/schema/key mapping and invariants; Consistency point, replay/cutover permissions, actual validation and recovery methods.

**Boundary:** Destructive source deletion is never implied by migration. A rollback may not restore writes made after cutover; report actual capability and separate authority.

## Questions with outputs

Record the question ID **and text**, concise answer/applicability and source references. These are evidence acquisition aids, not a recurring Customer interview.

| ID / question | Source | Record | Unknown/contradiction |
| --- | --- | --- | --- |
| N11-Q1 — Which exact data set and consistent point are transferred? | source snapshot/range | population manifest | Unknown range prevents completeness claim. |
| N11-Q2 — How are keys, types, nulls and relationships transformed? | mapping and schemas | versioned mapping | No silent lossy conversion. |
| N11-Q3 — What proves content equivalence beyond counts? | independent reconciliation rules | key/value/aggregate checks | Counts alone are insufficient. |
| N11-Q4 — Has any partial load/cutover already happened? | checkpoints and target observations | replay/cutover record | Observe before repetition or source removal. |

## Subject WorkSteps

<a id="N11-W1"></a>
### N11-W1 — Identify population and authority

**Entry:** Applicable Execution Admission and accepted subject plan; preceding selected WorkStep complete.

**Inputs:** source/target, consistency and access rules.

**Method:** Record immutable snapshot/range/watermark and target baseline; resolve concurrent-write and action permissions.

**Required Result:** population and authority manifest.

**Verification / Evidence:** Boundaries and consistency are observable.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Missing essential consistency rule is reported.

<a id="N11-W2"></a>
### N11-W2 — Validate mapping

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** schemas, keys, constraints and transformation.

**Method:** Trace each required source field/property to target; test boundary/null/collision examples with independent expectations.

**Required Result:** mapping validation.

**Verification / Evidence:** No undocumented loss, default or key collision.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Only authorized mappings proceed.

<a id="N11-W3"></a>
### N11-W3 — Rehearse when contracted

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** representative data and isolated target.

**Method:** Execute the declared rehearsal and reconciliation; preserve exceptions and measured limits. Do not infer live approval from rehearsal.

**Required Result:** rehearsal observations or explicit inapplicability.

**Verification / Evidence:** Agreed rehearsal obligations satisfied.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** No mandatory invented production environment.

<a id="N11-W4"></a>
### N11-W4 — Transfer with effect identity

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** approved mapping, checkpoints and current target.

**Method:** Check previous effects; apply the authorized batch/transaction scheme and retain keys, counts, rejects and checkpoints.

**Required Result:** migration execution ledger.

**Verification / Evidence:** Actual target and checkpoints agree with source selection.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Uncertain partial effects require reconciliation before replay.

<a id="N11-W5"></a>
### N11-W5 — Reconcile and establish use

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** target data, invariants and cutover authority.

**Method:** Compare keys, content/aggregates, referential and domain invariants against independent source calculation; perform only authorized cutover.

**Required Result:** reconciliation and cutover state.

**Verification / Evidence:** Explain every mismatch/rejection; verify consumer use if cutover required.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** No success from counts alone.

<a id="N11-W6"></a>
### N11-W6 — Deliver migration Result

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** manifest, ledger, checks and actual state.

**Method:** State migrated population, mappings, exceptions, replay position and source/target disposition with evidence.

**Required Result:** migration Result.

**Verification / Evidence:** All required invariants and effect conditions supported.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Do not delete source merely to tidy a completed Task.

No assigned Operation is completed merely by describing this algorithm. Produce its real subject output and return it to the existing Twill operation boundary. Do not assign the next Activity or accept your own work.

## Decision closure for every material subject Result

Apply the [shared subject binding](../../references/subject-binding.en.md) and [closed decision policy](../../../language/policies/DECISION-POLICY.en.md). Every selected WorkStep/question yields an actual assessment of the original obligation, identified Evidence or its absence, a closed outcome (DC05 plus the subject-specific class from [coverage](../../../catalogue/decision-coverage.json)), and an Executor-authorized action or recorded blocked dependency. Reviewer must independently evaluate the submitted Result under its assigned Twill Operation; detection and disclosure alone do not satisfy a violated preservation obligation. Do not invent new Workflow branches or subject activity results.
