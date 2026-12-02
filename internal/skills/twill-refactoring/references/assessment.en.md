# Structural assessment method — A06-V1/V2

This is the authoritative subject assessment method for [twill-refactoring](../SKILL.md), not an extra Phase, Role or repository-wide audit. Canonical process decisions remain in twill-activity.

## 1. Evidence boundary

Identify the Task delta and the GREEN source by accessible commit or immutable snapshot. Read changed responsibilities and necessary direct dependencies/callers. Record why each boundary is included; do not expand merely because more code exists. Reuse verified Task facts only while relevant revisions and conditions match. Customer assertion, generated prose and passing tests are not structural evidence by themselves.

A concern names **location → structural relation → actual consequence**. For example: `service.py:calculate` reads `transport._state['rate']`; the domain calculation knows a private transport representation; changing that representation forces a domain edit and prevents isolated calculation tests. Do not diagnose from line count alone.

## 2. Nine dimensions

Complete each row with `supported`, `concern`, `not_applicable` or `undetermined`, precise source/Evidence references, and grounds. A nonapplicable dimension requires a reason from the real code. Missing analyzer output is not no opportunity. These are assessment labels, not new Twill states.

| Dimension ID | Observe and ask | Candidate method when a consequential problem exists | Before/after proof and guard |
|---|---|---|---|
| responsibility_cohesion | Do a unit's statements serve one reason to change? Are parsing, calculation, output and error handling inseparable? | Extract cohesive calculation/validation or move a responsibility to its owner | Trace one concrete change to fewer unrelated responsibilities. Avoid one-line forwarding classes. |
| coupling_direction | Which imports, mutable objects, private fields or representation details cross boundaries? Are cycles or infrastructure dependencies necessary? | Pass the data needed, isolate I/O adapter, remove knowledge of unrelated internals | Enumerate changed dependency edges and demonstrate original interface behavior. Do not hide imports behind dynamic lookup. |
| control_complexity | Where do independent cases nest or branch? Which conditions repeat? | Guard clauses, decompose a conditional or extract a coherent computation | Same representative cases; compare entire affected logic and comprehensibility. A low wrapper score alone is not benefit. |
| behavioral_duplication | Which rule, validation or transformation would need synchronized edits? | Consolidate one genuinely shared rule at the right boundary | Count semantic edit sites, not token matches. Keep unrelated superficially similar code separate. |
| change_locality | Which concrete small change crosses unrelated modules? | Move ownership of the rule, expose a stable minimal boundary | Name a representative change and show affected sites before/after without implementing unrelated features. |
| interface_encapsulation | Is necessary input/output explicit? Does code leak or depend on internal representation? | Narrow parameter/result boundary; encapsulate a volatile detail | Existing public call signatures, error contracts and effects retained; no speculative abstraction hierarchy. |
| computation_effects | Are deterministic decisions mixed with filesystem/network/output effects? | Separate calculation from adapter effects | Run computation without those effects; preserve ordering, exceptions and side-effect conditions at public boundary. |
| testability_isolation | Can relevant decisions be tested with controlled inputs, without global mutable state or unrelated services? | Pass necessary dependencies/data at an internal seam | Run the original behavior checks; show the formerly coupled unit can be exercised independently. No broad testing platform. |
| abstraction_cost | Are there empty wrappers, excessive indirection, generic machinery or fragmentation without purpose? | Inline or simplify an unnecessary layer | Same behavior with fewer concepts/paths, no increased duplication/coupling; not just fewer files. |

## 3. Candidate and decision method

List only supported candidates. Each candidate records problem/location, maintenance consequence, proposed transformation, affected boundary, expected gain, preservation feasibility and risks. Classify it as `actionable`, `not_worthwhile`, `outside_scope`, or `undetermined`, with grounds.

Choose one concrete actionable candidate with clear impact and bounded preservation risk; justify the choice without arbitrary scoring weights. An actionable candidate cannot be silently relabelled no opportunity. Selection does not consume the attempt; product transformation under the accepted hypothesis does.

When none remains actionable, the unchanged case is valid only if the assessment is materially complete and current and rejections are specific. `GREEN already`, `common parser exists`, `task small`, `no timing gain`, `analyzer unavailable`, `refactoring risky` without located facts are insufficient grounds. An unresolved material concern or missing preservation evidence means **undetermined**, not no opportunity. An unrelated/out-of-scope opportunity is deferred; if all remaining in-scope concerns are shown nonactionable, baseline retention may be justified.

Do not manufacture a candidate when the code is already cohesive; do not assert global optimality. The conclusion concerns the inspected boundary under this Contract only.

## 4. One structural objective

Fix one hypothesis and benefit criterion before changing code. `Separate quote computation from CLI adapter` can require several helper extractions, moving an internal function and adapting callers. That is one transformation objective. `Extract calculation` followed after failure by `replace persistence framework` is another hypothesis and is prohibited.

Preserve the original baseline, selected hypothesis, scope, criterion and attempt history across agents. Focused checks and necessary incremental corrections before final Submission do not create new attempts. They must serve the SAME criterion, not search for a different benefit. After a failed-attempt decision, restore instead of reopening optimization. A subsequently permitted Remediation addresses frozen Findings within this objective or its reporting/restoration; it cannot license a second experiment.

## 5. Behavior baseline and unknowns

Identify observable behavior, not only successful examples: public interfaces, output/error streams, numeric/text precision, error types, state/effect ordering and documented limits relevant to the change. Keep accepted test expectations. Assess whether their existing coverage is sufficient for the chosen transformation. Additional preservation checks are created only when their development is authorized in the concrete Contract; they preserve rather than redefine expected behavior. If capability/coverage is insufficient, resolve via the existing gate or unmet-obligation decision, not by calling compilation sufficient.

The no-code rule for verification of initial factual premises is unchanged. Initial structure inspection uses existing commands/read access; a new analysis tool is not required to admit a Task. Analysis programs shipped in this evaluation are offline demonstrations, not a mandatory dependency of the skill.

## 6. Mandatory automated evidence and focused semantic review

The operator/harness profile **selects the applicable analyzers and mandatory measurements** for the current source/language/checkpoint. Executor and Reviewer must not choose a subset, weaken thresholds, switch a tool off, or silently substitute their own source review. The harness runs configured analyzers together and delivers normalized before/after measurements **plus resolvable primary reports**, exact scope, provider versions, rule/config digests and coverage. Reuse evidence only if current revisions and rules are comparable.

- **Available configured analyzers:** run them and consume their results. AI does not spend tokens searching/counting problems already covered by a machine observation. Deterministic checks identify confirmed forbidden imports, missing coverage, wrong revision and directly failed preserved obligations.
- **Unavailable or failed analyzer:** record source, failure and exact mandatory metric gap as `undetermined`. Run other analyzers independently. Manual source examination can supplement the missing result but cannot fabricate Code Health, LCOM, clone density, complexity, provider execution or complete coverage.
- **Applicable semantic ambiguity:** after the machine output, inspect the **cited source locations** to judge ownership of domain rules, necessary abstraction, coupling consequences, testability and behavior preservation. A favorable score alone is not structural improvement.
- **Reviewer independence:** reopen raw provider reports, code and operator profiles. Verify that the proposed action uses the original Twill decision classes; a tool warning is not automatically a mandatory Finding.

Refer to [tool-driven evidence rules](tool-driven-evidence.en.md), whose compact decision report must contain measured facts, mechanical conclusions, semantic questions and action references. A passing quality gate never substitutes for the nine-dimension source-grounded assessment. No tool selection belongs to AI.

Compare the entire changed boundary, including extracted functions/classes, introduced files and callers needed to assess the structure. A smaller wrapper's complexity with increased total complexity is not an improvement claim. Never average Code Health, LCOM, percentages or incompatible provider metrics. Existing debt is distinct from new violations. Lower duplication can increase coupling and mix unrelated domain rules.

A qualitative structural gain is possible without performance speedup, but **a configured mandatory analyzer's missing measurement remains an unresolved required Evidence gap**. Record it through the existing DC10/DC29/DoD authority instead of declaring `improvement_verified` or `no_justified_opportunity` on a silently smaller evidence set. Only the authorized Task mechanism may change a requirement or grant an explicit exception.

Quantitative time/resource claims alone require the established measurement protocol and relative uncertainty no greater than 3%, with a predeclared difference rule. Token-efficiency claims require actual model usage events for Executor, Reviewer and coordinator, not estimates from answer length. Qualitative evidence cannot be relabeled a verified token reduction.
