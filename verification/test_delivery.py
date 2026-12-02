"""Delivery-specific negative checks; not an external state authority."""
from pathlib import Path
import copy,json,sys,tempfile,shutil,unittest
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
import package_check as pc
from evaluate_cases import evaluate
from policy_checks import delivery
class DeliveryTests(unittest.TestCase):
 def test_all_twenty_goals_require_delivery_even_without_release(self):
  for p in (ROOT/'discoverable-goals').glob('*/workflow.json'):
   w=pc.read(p);f={x:True for x in w['completion_predicates']};f['options']={'publish':False,'adopt':False}
   c={'kind':'goal_completion','goal_skill':w['name'],'facts':f}
   self.assertEqual(evaluate(ROOT,c),'supported')
   for key in ['delivery_target_resolved','delivery_result_verified_at_target','delivery_notification_sent','delivery_evidence_recorded']:
    f[key]=False;self.assertEqual(evaluate(ROOT,c),'not_supported');f[key]=True
 def test_no_new_subject_node(self):
  for p in (ROOT/'discoverable-goals').glob('*/workflow.json'):
   w=pc.read(p);self.assertFalse(w['delivery']['additional_activity_required']);self.assertFalse(any(s['subject']=='twill-delivery'for s in w['steps']))
 def test_service_needs_report(self):
  f={'target_resolved':True,'placement_authorized':True,'items':[{'at_designated_target':True,'identity_verified':True,'accessible':True}],'service':True,'notification_sent':True,'evidence_recorded':True,'goal_met':True}
  self.assertEqual(delivery(f),'service_report_missing');f['service_report_included']=True;self.assertEqual(delivery(f),'delivered_goal_confirmed')
 def test_no_mandatory_read_receipt(self):
  f={'target_resolved':True,'placement_authorized':True,'items':[{'at_designated_target':True,'identity_verified':True,'accessible':True}],'notification_sent':True,'evidence_recorded':True,'goal_met':True,'acknowledged':False}
  self.assertEqual(delivery(f),'delivered_goal_confirmed');f['acknowledgement_required']=True;self.assertEqual(delivery(f),'await_contractual_acknowledgement')
 def test_failure_report_is_not_task_success(self):
  f={'target_resolved':True,'placement_authorized':True,'items':[{'at_designated_target':True,'identity_verified':True,'accessible':True}],'notification_sent':True,'evidence_recorded':True,'goal_met':False}
  self.assertEqual(delivery(f),'failure_report_delivered_task_not_successful')
 def test_mutated_goal_delivery_rejected(self):
  with tempfile.TemporaryDirectory()as td:
   r=Path(td)/'copy';shutil.copytree(ROOT,r,ignore=shutil.ignore_patterns('__pycache__','executed'))
   p=r/'discoverable-goals/twill-review-result/workflow.json';w=pc.read(p);w['delivery']['required']=False;p.write_text(json.dumps(w));self.assertTrue(any('mandatory delivery'in x for x in pc.check_workflow(r,p)))
 def test_original_sixteen_scenario_invites_identified(self):
  self.assertEqual(len(list((ROOT/'evaluation/inputs/scenarios').glob('*.json'))),16)
if __name__=='__main__':unittest.main()
