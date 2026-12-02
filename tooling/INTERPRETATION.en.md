# Normalized metrics → bounded structural recommendations → Twill decisions

The selected Harness checkpoint emits primary data first and a compact derived report second. Neither a provider's summary nor a model-generated recommendation is the original Contract or an acceptance decision.

## Required compact record for each material finding

`obligation_ref; checkpoint; baseline_revision; candidate_revision; scope_ref; provider; version; configuration_digest; metric_key; unit; baseline_value; candidate_value; coverage; raw_report_ref+sha256; mechanical_classification; semantic_question; proposed_existing_decision_class; actor_authority; actual_action_ref_or_missing_dependency`

A missing value must be represented explicitly as unavailable, never zero. The record may preserve its native fields. This template is not a fabricated runnable native Sonar/CodeScene schema.

## Decision table — evidence interpretation, NOT automatic Acceptance

| Evidence / contradiction | Machine conclusion (only when supported) | Permitted next step under existing Twill |
|---|---|---|
| Current new forbidden import under pinned architecture rule | `refuted` for that original architecture obligation | Executor fixes within authorized Scope; Reviewer records an original-criterion violation/Finding only in permitted window. No Code Health score compensates. |
| Unchanged historical forbidden import | `existing_debt` observation, not automatic new Task failure | Determine if the original Task requires its repair. Do not silently add new work or silently waive the actual obligation. |
| Forbidden dependency disappears under complete comparable scans | observed elimination of that relation | Record one applicable property with DC10; still assess other criteria and behavior. |
| Required provider not run, invalid report or incomplete coverage | `undetermined` | Obtain permitted evidence or return an unresolved prerequisite to authorized role. No no-opportunity, no `improvement_verified`. |
| New unit simplifies wrapper but increases whole-boundary complexity | `nominal_local_change_not_proved_whole_improvement` | Evaluate source ownership, control flow, coupling and abstraction cost before fixing one hypothesis. |
| Clones vanish, number of domain-coupled modules grows | incomplete semantic benefit proof | Decide whether former clones implement one genuinely shared domain rule. Lower tokens alone are not an improvement. |
| Code Health improves, behavior is broken | preserved behavior `refuted` | Candidate cannot be accepted; follow DC29 failure/restoration under original Task authority. |
| Both architecture/metrics and required behavior pass | mechanical evidence is applicable, but no automatic structural benefit | Executor/Reviewer assess nine dimensions and one admitted hypothesis through DC29; Reviewer owns original DoD/Acceptance. |
| Reported changes are from different revisions/configurations | `undetermined` | Recompute or obtain actually comparable primary evidence. |
| High or unchanged score with meaningful unmeasured architectural concern | numerical trend is not a no-opportunity decision | Inspect located concern and explain disposition, not cosmetic skip. |
| Attempt fails and original GREEN not verified restored | restoration not confirmed | Use existing DC29 failure/restoration authority, no second independent hypothesis. |

## Executor and Reviewer responsibilities

**Executor** reads the machine report (instead of discovering/counting each issue manually), examines only source evidence needed for ambiguity, documents candidate dispositions and one hypothesis, performs authorized transformation and checks real preservation. **Reviewer** independently validates version/scope/config, primary reports, machine conclusions, adverse observations and consequences; no automatic Finding registration or extra review window is created. The existing Twill WorkProtocol, DC29/DoD and permissions remain unchanged.

## Scope of quantification

Provider metrics do not combine across algorithms, languages or history windows. Sums require disjoint units; percent/density requires its denominator and provider methodology; CodeScene file scores are a distribution and any aggregate must be provider-reported with its weights. Historical debt remains separately named. To measure reduced AI effort, actual model usage event records and a comparable control run are required. Token counts inferred from final prose are not evidence.
