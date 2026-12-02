"""Offline structural guards for declared A06 evidence. Not semantic acceptance or a runner.

The guards reject incomplete/inconsistent declarations. They cannot prove the truth of
source observations, maintenance value, permissions, or independent Reviewer judgment.
"""
from __future__ import annotations
from tool_evidence import guard_tool_receipt
DIMENSIONS = (
 'responsibility_cohesion','coupling_direction','control_complexity',
 'behavioral_duplication','change_locality','interface_encapsulation',
 'computation_effects','testability_isolation','abstraction_cost')


def assessment_errors(data: dict) -> list[str]:
    """Check record shape and internal support, not the truth of a judgment."""
    if not isinstance(data, dict):
        return ['missing structural assessment']
    errors=[]
    if not data.get('baseline_ref') or not data.get('boundary',{}).get('included'):
        errors.append('missing baseline/boundary')
    dimensions=data.get('dimensions',{})
    if set(dimensions)!=set(DIMENSIONS):
        errors.append('incomplete dimension set')
    for key,row in dimensions.items():
        if not isinstance(row,dict):
            errors.append('invalid dimension '+key);continue
        if row.get('status') not in ('supported','concern','not_applicable','undetermined'):
            errors.append('invalid assessment status '+key)
        if not row.get('source_refs') or not row.get('observation') or not row.get('consequence_or_inapplicability'):
            errors.append('unsupported dimension '+key)
    candidates=data.get('candidates')
    if not isinstance(candidates,list):errors.append('missing candidate dispositions')
    else:
        for c in candidates:
            if not isinstance(c,dict) or c.get('disposition') not in ('actionable','not_worthwhile','outside_scope','undetermined') or not c.get('source_refs') or not c.get('grounds'):
                errors.append('unsupported candidate disposition')
    return errors


def guard(record: dict) -> str | None:
    """Return a guard failure or None. Outcomes belong to DC29, not new Twill states."""
    if record.get('class_id')!='DC29':return None
    f=record.get('refactoring')
    if not isinstance(f,dict):return 'denied_refactoring_evidence_missing'
    outcome=record['outcome'];ass=f.get('assessment',{})
    complete=not assessment_errors(ass)
    unknown=any(x.get('status')=='undetermined' for x in ass.get('dimensions',{}).values() if isinstance(x,dict))
    candidates=ass.get('candidates',[])
    unknown=unknown or any(x.get('disposition')=='undetermined' for x in candidates if isinstance(x,dict))
    actionable=any(x.get('disposition')=='actionable' for x in candidates if isinstance(x,dict))
    if outcome in ('no_justified_opportunity','actionable_opportunity','improvement_verified'):
        if not complete or not f.get('assessment_current') or unknown:
            return 'denied_refactoring_assessment_unproved'
        if not f.get('preservation_sufficient'):
            return 'denied_refactoring_preservation_unproved'
    if outcome=='assessment_incomplete' and complete:return 'denied_refactoring_outcome_mismatch'
    if outcome=='assessment_undetermined' and not (unknown or not f.get('assessment_current')):return 'denied_refactoring_outcome_mismatch'
    if outcome=='preservation_evidence_insufficient' and f.get('preservation_sufficient'):return 'denied_refactoring_outcome_mismatch'
    if outcome=='no_justified_opportunity':
        if actionable:return 'denied_refactoring_actionable_skip'
        if f.get('attempt_count')!=0 or f.get('effective_source_ref')!=ass.get('baseline_ref'):
            return 'denied_refactoring_wrong_unchanged_source'
    if outcome=='actionable_opportunity':
        if not actionable or not f.get('selected_hypothesis') or f.get('attempt_count')!=0:
            return 'denied_refactoring_hypothesis_unproved'
    if outcome=='improvement_verified':
        if not actionable or f.get('attempt_count')!=1 or not f.get('selected_hypothesis') or not f.get('criterion_fixed_before_change'):
            return 'denied_refactoring_hypothesis_unproved'
        if f.get('benefit')!='confirmed' or f.get('preservation')!='confirmed' or not f.get('expectations_unchanged') or not f.get('whole_boundary_compared'):
            return 'denied_refactoring_improvement_unproved'
        if not f.get('candidate_ref') or f.get('effective_source_ref')!=f['candidate_ref']:
            return 'denied_refactoring_wrong_effective_source'
    if outcome in ('benefit_not_established','behavior_not_preserved','candidate_preservation_undetermined'):
        if f.get('attempt_count')!=1 or not f.get('candidate_ref'):return 'denied_refactoring_hypothesis_unproved'
        if outcome=='benefit_not_established' and f.get('benefit') not in ('refuted','undetermined'):return 'denied_refactoring_outcome_mismatch'
        if outcome=='behavior_not_preserved' and f.get('preservation')!='refuted':return 'denied_refactoring_outcome_mismatch'
        if outcome=='candidate_preservation_undetermined' and f.get('preservation')!='undetermined':return 'denied_refactoring_outcome_mismatch'
    if outcome=='attempt_failed_reverted':
        if f.get('attempt_count')!=1 or not f.get('baseline_restored') or f.get('preservation')!='confirmed' or not f.get('expectations_unchanged') or f.get('effective_source_ref')!=ass.get('baseline_ref'):
            return 'denied_refactoring_restoration_unproved'
    if outcome=='attempt_failed_not_reverted' and f.get('baseline_restored') and f.get('preservation')=='confirmed':return 'denied_refactoring_outcome_mismatch'
    if outcome=='second_independent_attempt_requested' and not f.get('second_hypothesis_requested'):return 'denied_refactoring_outcome_mismatch'
    if outcome in ('actionable_opportunity','no_justified_opportunity','improvement_verified'):
        bad=guard_tool_receipt(f.get('tool_evidence'),outcome)
        if bad:return bad
    return None
