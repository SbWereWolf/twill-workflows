"""Offline evaluation of already classified material conclusions.

Evaluates whether a proposed role/action/record is allowed by the normative finite table.
Never classifies arbitrary world facts semantically and never performs a Twill transition.
"""
from pathlib import Path
import argparse,json

def read(p):return json.loads(Path(p).read_text(encoding='utf8'))

REQ={'source_obligation_ref','result_revision_ref','observation','assessment','decision_ref','action_status','actor','class_id','outcome','context','action'}

def evaluate(root:Path,rec:dict)->str:
 reg=read(root/'language/decisions/decision-classes.json');classes={c['id']:c for c in reg['classes']}
 actions=read(root/'language/decisions/action-types.json')['actions']
 if not REQ<=set(rec) or any(rec[k] in ('',None) for k in REQ):return 'denied_incomplete_material_record'
 if not(rec.get('evidence_refs') or rec.get('evidence_absence_reason')):return 'denied_no_evidence_or_absence'
 if rec['class_id']not in classes:return 'denied_unknown_class'
 c=classes[rec['class_id']]
 outcome=next((o for o in c['outcomes'] if o['id']==rec['outcome']),None)
 if outcome is None:return 'denied_outcome_not_closed'
 ctx=rec['context']
 if ctx not in c['contexts'] or reg['context_actors'].get(ctx)!=rec['actor']:return 'denied_wrong_actor_or_context'
 expected=outcome['actions'].get(ctx)
 if expected is None or expected!=rec['action'] or expected not in actions:return 'denied_unauthorized_action'
 if ctx not in actions[expected]['contexts'] or rec['actor']not in actions[expected]['authorized_roles']:return 'denied_unauthorized_action'
 if not rec.get('task_assignment_valid',True):return 'denied_missing_actual_assignment'
 if rec['action_status']not in ('completed','pending'):return 'denied_invalid_decision_status'
 if rec['action_status']=='pending':
  if not rec.get('pending_reason') or not rec.get('pending_actor_ref') or rec.get('continued_dependently',False):return 'denied_pending_without_blocker'
  return 'allowed_pending_blocked_continuation'
 if not rec.get('actual_action_evidence_refs'):
  return 'denied_no_actual_action_record'
 if rec['class_id']=='DC29':
  from refactoring_checks import guard
  failure=guard(rec)
  if failure:return failure
 if expected=='register_finding_in_window' and not (rec.get('findings_window_open') and rec.get('original_obligation_grounded')):return 'denied_unallowed_finding_window'
 if expected=='request_authorized_repeat' and not (rec.get('strict_subset_proven') and rec.get('prior_closures_valid')):return 'denied_no_strict_decrease'
 if expected=='accept_on_original_dod' and not (rec.get('original_dod_all_confirmed') and rec.get('outstanding_empty') and rec.get('current_evidence_applicable') and rec.get('assigned_reviewer_decided')):return 'denied_unmet_acceptance'
 if expected=='confirm_task_completion' and not (rec.get('goal_met') and rec.get('all_activity_acceptances') and rec.get('delivery_verified') and rec.get('notification_sent')):return 'denied_unmet_task_completion'
 if expected=='record_verified_placement' and not rec.get('target_readback_match'):return 'denied_no_actual_target_readback'
 if expected=='complete_transfer_record' and not (rec.get('handoff_readback') and rec.get('notification_sent')):return 'denied_unsent_or_unrecorded_handoff'
 if expected=='record_permitted_effect' and not (rec.get('effect_authorized') and rec.get('preservation_evidence_applicable')):return 'denied_unproved_effect_permission'
 if expected=='confirm_criterion' and not rec.get('current_evidence_applicable'):return 'denied_stale_criterion_evidence'
 if expected=='record_warranted_assessment' and not rec.get('report_criterion_proven'):return 'denied_unproved_report'
 if expected=='record_service_failure_not_success' and rec.get('claimed_goal_success'):return 'denied_failure_report_as_success'
 if expected in ('correct_before_submission','remove_unrelated_change','correct_within_authorized_work') and not (rec.get('work_authorized') and not rec.get('result_already_submitted')):return 'denied_unpermitted_mutation'
 if expected=='apply_only_if_authorized' and not rec.get('external_action_authorized'):return 'denied_unpermitted_external_effect'
 if expected=='record_authorized_nonapplication' and not rec.get('original_contract_permits_nonapplication'):return 'denied_unapproved_skip'
 if expected=='record_deferred_proposal' and (rec.get('alters_active_contract') or rec.get('launches_new_task')):return 'denied_unapproved_scope_expansion'
 return 'allowed_recorded_action'

def check_cases(root:Path):
 cases=read(root/'evaluation/decision/cases.json');expected=read(root/'evaluation/decision/answers.json')
 results=[]
 for case in cases:
  res=evaluate(root,case['record']);results.append({'id':case['id'],'actual':res,'expected':expected.get(case['id']),'passed':res==expected.get(case['id'])})
 return {'total':len(results),'passed':sum(r['passed']for r in results),'failed':[r for r in results if not r['passed']],'results':results}

def main():
 a=argparse.ArgumentParser();a.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);a.add_argument('--output',type=Path);p=a.parse_args();r=check_cases(p.root)
 if p.output:p.output.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({'total':r['total'],'passed':r['passed'],'failed':r['failed']},ensure_ascii=False,indent=2));raise SystemExit(r['passed']!=r['total'])
if __name__=='__main__':main()
