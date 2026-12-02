"""Pure checks over declared records. No source truth oracle, agent runner, or state mutations."""
from __future__ import annotations

def understanding(facts:dict)->str:
    if not facts.get('to_be_clear') or not facts.get('as_is_boundary_clear') or not facts.get('gap_clear'):return 'clarify_before_dependent_work'
    if facts.get('material_conflict'):return 'clarify_before_dependent_work'
    claims=facts.get('claims',[])
    for c in claims:
        if c.get('kind')=='normative':
            if not c.get('decision_source'):return 'clarify_before_dependent_work'
            continue
        if c.get('used_as_premise',True) is False:continue
        if c.get('new_code_written'):return 'method_not_allowed'
        if not c.get('evidence_resolvable') or not c.get('applicable_now'):return 'verify_affected_fact'
        if c.get('verified_task_record') and c.get('recorded_verified'):continue
        if c.get('independent_observation') and c.get('method')in ('existing_command','source_read','config_read','data_read','external_primary_source'):continue
        return 'verify_fact_not_customer_assurance'
    return 'basis_supported_by_declared_evidence'

def residual(f:dict)->str:
    before,after=set(f['before']),set(f['after'])
    if not f['same_meaning']or not f['prior_closures_valid']:return 'deny_repeat'
    if not after:return 'evaluate_DoD'
    return 'allow_repeat' if after<before else 'deny_repeat'

def data_graph(f:dict)->str:
    ids=f['ids'];edges=f['edges']
    if len(set(ids))!=len(ids)or len(set(map(tuple,edges)))!=len(edges):return 'invalid_graph'
    if any(a not in ids or b not in ids for a,b in edges):return 'invalid_graph'
    parents={i:set()for i in ids}
    for a,b in edges:parents[b].add(a)
    done=set()
    while len(done)<len(ids):
        ready={i for i in ids if i not in done and parents[i]<=done}
        if not ready:return 'invalid_graph'
        done|=ready
    return 'valid_graph'

def delivery(f:dict)->str:
    """Decision over declared observations; not proof that a remote delivery occurred."""
    if not f.get('target_resolved') or not f.get('placement_authorized'): return 'resolve_destination_before_delivery'
    items=f.get('items',[])
    if not items or any(not x.get('at_designated_target') or not x.get('identity_verified') or not x.get('accessible') for x in items):return 'delivery_incomplete'
    if f.get('service') and not f.get('service_report_included'):return 'service_report_missing'
    if not f.get('notification_sent') or not f.get('evidence_recorded'):return 'transfer_incomplete'
    if f.get('acknowledgement_required') and not f.get('acknowledged'):return 'await_contractual_acknowledgement'
    return 'delivered_goal_confirmed' if f.get('goal_met') else 'failure_report_delivered_task_not_successful'

def policy(kind:str,f:dict)->str:
    if kind=='delivery':return delivery(f)
    if kind=='understanding':return understanding(f)
    if kind=='remediation':return residual(f)
    if kind=='graph':return data_graph(f)
    if kind=='window':return 'deny' if f['used']>=2 or f.get('correction_review')else 'existing_permitted_window'
    if kind=='external_verdict':
        if not f['capture_complete']or(f['verdict']=='inconclusive'and not f['uncertainty_permitted']):return 'report_not_complete'
        return 'report_can_be_accepted_not_subject'
    if kind=='documentation':return 'document_required' if f['document_goal']or f['task_code_changed']else 'review_unchanged_result'
    if kind=='external_effect':return {'unknown':'observe_before_repeat','done':'verify_actual_result','not_done':'apply_only_if_authorized'}[f['state']]
    if kind=='deviation':return 'CustomerDecision_required'if f['repeated']else 'one_CorrectionDirective'
    if kind=='resume':return 'recheck_affected_basis'if f['evidence_stale']else 'resume_current_operation'
    if kind=='metadata':return 'allowed_metadata_maintenance'if f['authorized_release']and not f['behavior_changed']and f['fixture_matches_designated_version']else 'not_authorized'
    raise ValueError('Unknown deterministic policy '+kind)
