---
name: twill-codebase-familiarization
description: "Build an evidence-supported map of an identified unfamiliar codebase for the assigned bounded orientation questions, without requiring a desired product change. Internal subject method; load only through an assigned Task Goal Skill, not as an automatically discovered Task choice."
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

# twill-codebase-familiarization

This internal Subject Activity Skill defines **what Result to obtain and how**, not another WorkProtocol. Read the selected Goal Skill's binding first. A composition may select a bounded result segment or bind accepted external inputs; it must not fabricate prerequisite Evidence or weaken Twill. Lifecycle and role authority remain in [twill-activity](../twill-activity/SKILL.md). Use the [subject clauses](references/contract.en.md) and [descriptor](subject.json) for the immediate Contract.

## Goal and Result

**Goal:** Build an evidence-supported map of an identified unfamiliar codebase for the assigned bounded orientation questions, without requiring a desired product change.

**Result:** Codebase map: identity, components, entry points, representative flows, build/run facts, dependencies, preservation constraints and explicit unknowns.

**Inputs:** Repository or source snapshot with retrievable revision; Orientation questions and scope, available documents; Authorized read/run methods and confidentiality boundaries.

**Boundary:** Unknown architecture is an allowed reported fact, not carte blanche for a whole-estate audit. The Goal Contract defines whether missing runtime evidence is acceptable.

## Questions with outputs

Record the question ID **and text**, concise answer/applicability and source references. These are evidence acquisition aids, not a recurring Customer interview.

| ID / question | Source | Record | Unknown/contradiction |
| --- | --- | --- | --- |
| N01-Q1 — Which exact snapshot and packages are in scope? | repository/manifest | identity record | Missing identity prevents revision-specific claims. |
| N01-Q2 — Which real entry points and flows answer the orientation questions? | declarations, routes, imports | flow map | Mark a missing edge or bounded unknown, not an invented call. |
| N01-Q3 — What can actually be built or run with granted access? | build config, lockfiles, runtime | run evidence | Static-only is acceptable only if the Contract permits it. |
| N01-Q4 — Which conclusions are observed, inferred or unresolved? | source locators and command logs | confidence and limits | Do not turn unknowns into facts or automatically into remediation. |

## Subject WorkSteps

<a id="N01-W1"></a>
### N01-W1 — Identify and bound

**Entry:** Applicable Execution Admission and accepted subject plan; preceding selected WorkStep complete.

**Inputs:** source reference; orientation questions.

**Method:** Resolve the revision; inventory roots, manifests and existing documentation. Define the exact set of questions this map must answer.

**Required Result:** identity and scoped inventory.

**Verification / Evidence:** Re-read revision and manifest; map each inventory group to a question.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Continue only with a resolvable snapshot.

<a id="N01-W2"></a>
### N01-W2 — Locate ownership and entry points

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** inventory; runtime/route/build declarations.

**Method:** Follow actual application entry declarations, module exports, package dependencies and configuration owners. Separate third-party, generated and product code.

**Required Result:** component/dependency/entry-point map.

**Verification / Evidence:** Every asserted owner has a source locator.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Continue with evidence-backed entry points.

<a id="N01-W3"></a>
### N01-W3 — Trace representative behavior

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** selected entry points and scope.

**Method:** Trace inputs through calls, data stores and outputs for the agreed representative cases. Preserve inferred/conditional edges as such.

**Required Result:** source-linked flow descriptions.

**Verification / Evidence:** Resolve a start, intermediate owners and output for each contracted flow.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** If a necessary link is unknown, record its exact boundary.

<a id="N01-W4"></a>
### N01-W4 — Observe supported execution

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** permitted build/run methods; identity.

**Method:** Use existing commands only in the authorized environment; capture outputs and side-effect boundaries. If execution is out of scope, document the static basis instead.

**Required Result:** build/run observations or qualified static result.

**Verification / Evidence:** Command, exit, versions and environment identify every runtime claim.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Do not turn unavailable execution into a successful run.

<a id="N01-W5"></a>
### N01-W5 — Assemble reusable map

**Entry:** Applicable prior selected step complete under the same Contract.

**Inputs:** source facts, flows and observations.

**Method:** Answer each orientation question, cross-link components and list unresolved items and possible follow-up separately.

**Required Result:** versioned codebase map.

**Verification / Evidence:** Question coverage and source links; verify that the map enables the intended orientation.

**Completion:** Required observation/result is identified and its stated check is supported; otherwise record the exact unmet original condition.

**Subject continuation:** Return Result to twill-activity; no next subject is selected here.

No assigned Operation is completed merely by describing this algorithm. Produce its real subject output and return it to the existing Twill operation boundary. Do not assign the next Activity or accept your own work.

## Decision closure for every material subject Result

Apply the [shared subject binding](../../references/subject-binding.en.md) and [closed decision policy](../../../language/policies/DECISION-POLICY.en.md). Every selected WorkStep/question yields an actual assessment of the original obligation, identified Evidence or its absence, a closed outcome (DC05 plus the subject-specific class from [coverage](../../../catalogue/decision-coverage.json)), and an Executor-authorized action or recorded blocked dependency. Reviewer must independently evaluate the submitted Result under its assigned Twill Operation; detection and disclosure alone do not satisfy a violated preservation obligation. Do not invent new Workflow branches or subject activity results.
