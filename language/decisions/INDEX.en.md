# Decision class index — operational quick reference

This index is normative by reference to [decision-classes.json](decision-classes.json) and [action-types.json](action-types.json).
Identifiers DCxx and action IDs are **local packaging labels**, not new Twill Entities, Commands, Roles or States.
Load only the relevant class entry and its named action. Every material conclusion requires a current Evidence-or-absence record, assessment, a closed outcome, an actor-authorized decision and actual effect/continuation.

| ID | Material assessment | Allowed outcome codes | Authority contexts |
|---|---|---|---|
| DC01 | Factual premise and reusable input | `verified`, `contradicted`, `unverified_or_stale` | `Executor.Work`, `Reviewer.Inspection` |
| DC02 | TO-BE / AS-IS / gap comprehension | `clear_verified`, `material_conflict`, `material_gap_unknown` | `Executor.Work`, `Reviewer.Inspection` |
| DC03 | Phase DoR and Admission | `all_confirmed`, `criterion_refuted`, `criterion_undetermined` | `Executor.Work`, `Reviewer.Inspection` |
| DC04 | Immediate plan and SMARFit | `supported`, `refuted`, `undetermined` | `Executor.Work`, `Reviewer.Inspection` |
| DC05 | Individual subject WorkStep Result | `criterion_met`, `criterion_failed_repairable`, `criterion_failed_not_authorized`, `criterion_undetermined`, `inapplicable_with_prior_authorization` | `Executor.Work` |
| DC06 | Verification result classification | `valid_pass`, `valid_expected_negative`, `valid_unexpected_failure`, `invalid_or_interrupted`, `inconclusive` | `Executor.Work`, `Reviewer.Inspection` |
| DC07 | Side-effect classification | `necessary_authorized`, `explicitly_permitted`, `prohibited_within_scope`, `outside_scope_change`, `material_undetermined`, `optional_unimplemented_idea` | `Executor.Work`, `Reviewer.Inspection`, `Reviewer.CorrectionReview` |
| DC08 | Preservation of existing obligations | `preserved`, `violated`, `unverified_material` | `Executor.Work`, `Reviewer.Inspection`, `Reviewer.CorrectionReview` |
| DC09 | Scope compliance and extra implementation | `within_scope`, `confirmed_out_of_scope`, `alleged_or_undetermined` | `Executor.Work`, `Reviewer.Inspection` |
| DC10 | Evidence applicability | `applicable_current`, `stale_or_wrong_revision`, `missing_or_unresolvable` | `Executor.Work`, `Reviewer.Inspection`, `Reviewer.CorrectionReview` |
| DC11 | Executor Submission readiness | `conforming_supported`, `known_violation_repairable`, `known_violation_unrepairable_or_unauthorized`, `material_unverified` | `Executor.Work` |
| DC12 | Reviewer primary Inspection classification | `mandatory_violation_proven`, `no_obligation_violated`, `allegation_unverified`, `optional_improvement` | `Reviewer.Inspection` |
| DC13 | Findings window availability | `preparation_initial_open`, `execution_joint_open_once`, `already_final_frozen` | `Reviewer.Inspection` |
| DC14 | Original Finding closure outcome | `closure_proven_current`, `closure_refuted`, `closure_unverified`, `meaning_modified` | `Reviewer.CorrectionReview` |
| DC15 | Remediation residual after CorrectionReview | `empty_and_preserved`, `nonempty_strict_subset_preserved`, `not_strict_decrease`, `prior_closure_reintroduced`, `finding_meaning_mutated` | `Reviewer.CorrectionReview` |
| DC16 | Optional work and deferral | `outside_mandatory_scope`, `already_original_requirement`, `not_justified` | `Executor.Work`, `Reviewer.Inspection` |
| DC17 | DefinitionOfDone and phase Acceptance | `all_confirmed_and_no_outstanding`, `original_criterion_refuted`, `original_criterion_undetermined`, `outstanding_finding` | `Reviewer.DoDValidation` |
| DC18 | Confirmed ScopeDeviation and disciplinary branch | `no_confirmed_deviation`, `first_confirmed`, `repeated_confirmed`, `ordinary_failed_correction`, `suspected_without_proof` | `Reviewer.Inspection` |
| DC19 | Customer continuation after repeated deviation | `keep`, `replace`, `pending` | `Customer.Decision` |
| DC20 | External effect and repeat safety | `effect_observed_done`, `effect_observed_absent`, `effect_unknown`, `operation_not_authorized` | `Executor.Work` |
| DC21 | Delivery destination readiness | `authorized_and_resolvable`, `missing_or_ambiguous`, `unwritable_or_unreachable`, `unauthorized_target` | `Executor.Delivery` |
| DC22 | Delivery readback/identity | `verified_at_agreed_target`, `mismatch_or_wrong_target`, `not_observable`, `service_result_only_reported` | `Executor.Delivery` |
| DC23 | Handoff/notification completion | `recorded_and_sent_to_assigned_recipient`, `recorded_but_unsent`, `sent_to_wrong_recipient`, `missing_record_or_references`, `acknowledgement_required_but_pending` | `Executor.Delivery` |
| DC24 | Task Goal completion | `all_goal_predicates_and_delivery_confirmed`, `negative_assessment_is_goal_result`, `required_state_change_failed`, `material_goal_predicate_unverified`, `delivery_unconfirmed` | `Reviewer.TaskCompletion` |
| DC25 | External product conformance and defect assessment | `warranted_positive`, `warranted_negative`, `inconclusive_allowed_by_original_criteria`, `inconclusive_not_allowed_or_capture_incomplete` | `Executor.Work`, `Reviewer.Inspection` |
| DC26 | Causal diagnosis result | `cause_confirmed`, `leading_hypothesis_refuted`, `unresolved_allowed_by_contract`, `unresolved_not_permitted` | `Executor.Work`, `Reviewer.Inspection` |
| DC27 | Profiling / measurement claim | `measurement_supported`, `material_confounded_or_unreliable`, `run_failed_or_incomplete` | `Executor.Work`, `Reviewer.Inspection` |
| DC28 | Test package sensitivity and oracle | `coverage_and_sensitivity_valid`, `oracle_or_sensitivity_invalid`, `evidence_inconclusive` | `Executor.Work`, `Reviewer.Inspection` |
| <a id="dc29"></a>DC29 | Structural assessment and one coherent refactoring objective | `improvement_verified`, `no_justified_opportunity`, `attempt_failed_reverted`, `attempt_failed_not_reverted`, `second_independent_attempt_requested`, `assessment_incomplete`, `assessment_undetermined`, `preservation_evidence_insufficient`, `actionable_opportunity`, `benefit_not_established`, `behavior_not_preserved`, `candidate_preservation_undetermined`, `unrelated_opportunity` | `Executor.Work`, `Reviewer.Inspection` |
| DC30 | Integration/publication identity | `candidate_matches_target_verified`, `candidate_target_mismatch`, `identity_unverified` | `Executor.Work`, `Reviewer.Inspection` |
| DC31 | Service restoration outcome | `required_state_observed`, `still_unavailable_or_degraded`, `state_unverifiable` | `Executor.Work`, `Reviewer.Inspection` |
| DC32 | Data migration integrity outcome | `reconciliation_confirmed`, `mismatch_or_data_loss`, `incomplete_or_unverified` | `Executor.Work`, `Reviewer.Inspection` |
| DC33 | Software retirement outcome | `use_stopped_dependencies_accounted`, `still_in_use_or_dependency_unresolved`, `unverified_state` | `Executor.Work`, `Reviewer.Inspection` |
| DC34 | Task Contract specification | `complete_consistent_authorized`, `material_ambiguity_or_conflict`, `missing_criterion_or_basis` | `Executor.Work`, `Reviewer.Inspection` |
| DC35 | Sprint Task dependency/Goal coverage | `acyclic_full_coverage`, `cyclic_or_missing_coverage`, `unverified_children_or_publication` | `Executor.Work`, `Reviewer.Inspection` |
| DC36 | Documentation Result fidelity | `accurate_and_applicable`, `incorrect_or_incomplete`, `not_verified_or_stale`, `authorized_no_code_change_skip` | `Executor.Work`, `Reviewer.Inspection` |
| DC37 | Activity Goal / subject method selection | `applicable_and_inputs_verified`, `method_applicability_conflict`, `missing_input_evidence`, `unnecessary_activity_for_goal` | `Executor.Work` |

**Important:** a classified outcome is not automatically a completed decision. The designated actor must select its listed action and actually record it; unavailable authorization leaves an explicit pending decision and blocks dependent continuation.
An independent Reviewer assessment is not implied by an Executor self-check. New Findings are allowed only in the original permitted window. A disclosed prohibited side effect is still nonconforming.
A material observation not yet mapped by a specific subject class uses DC05 or DC06 under the existing Goal Contract, not an invented new continuation. If neither is applicable, record the original unmet obligation and route to the assigned authority; do not silently continue.
