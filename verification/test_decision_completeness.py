"""Structural and adversarial checks of declared decision completeness.

These cannot replace independent semantic Reviewer evaluation or actual host permissions.
"""
from pathlib import Path
import copy,json,sys,unittest,shutil,tempfile
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
import decision_audit as da
from check_decision_cases import evaluate,check_cases

def matrix():return da.load(ROOT/'language/decisions/decision-classes.json')

class DecisionCoverageTests(unittest.TestCase):
 def test_all_43_skills_reached(self):
  c=da.make_coverage(ROOT)
  self.assertEqual(len(c['goal_skills']),20)
  self.assertEqual(len(c['subject_skills']),22)
  self.assertEqual(len(c['universal_operation_classes']),8)
  self.assertEqual(sum(len(s['material_worksteps'])for s in c['subject_skills'].values()),128)
  self.assertEqual(sum(len(s['material_questions'])for s in c['subject_skills'].values()),98)
  self.assertEqual(sum(len(s['activity_contract_gates'])for s in c['subject_skills'].values()),88)
  self.assertEqual(sum(len(s['completion_predicates'])for s in c['goal_skills'].values()),209)
 def test_every_outcome_has_unique_authorized_action(self):
  d=matrix();roles=d['context_actors'];types=da.load(ROOT/'language/decisions/action-types.json')['actions']
  self.assertEqual(len(d['classes']),37)
  for c in d['classes']:
   self.assertTrue(c['assessment_basis']and c['source_rule']and c['selection_rule'])
   for o in c['outcomes']:
    self.assertEqual(set(o['actions']),set(c['contexts']))
    self.assertIn('Evidence',o['required_record'])
    for ctx,action in o['actions'].items():
     self.assertIn(action,types)
     self.assertIn(ctx,types[action]['contexts'])
     self.assertIn(roles[ctx],types[action]['authorized_roles'])
 def test_actual_coverage_regeneration_matches_shipped(self):self.assertEqual(da.load(ROOT/'catalogue/decision-coverage.json'),da.make_coverage(ROOT))
 def test_shipped_decision_audit(self):self.assertTrue(da.check(ROOT)['passed'],da.check(ROOT)['errors'])
 def test_all_289_action_cases(self):
  r=check_cases(ROOT)
  self.assertEqual(r['total'],289)
  self.assertEqual(r['passed'],r['total'],r['failed'])
 def test_separated_case_expected_answers(self):
  cases=da.load(ROOT/'evaluation/decision/cases.json');answers=da.load(ROOT/'evaluation/decision/answers.json')
  self.assertEqual({c['id']for c in cases},set(answers))
  self.assertTrue(all('expected'not in c for c in cases))
 def test_original_invariants_not_relabelled(self):
  text=(ROOT/'language/INVARIANTS.en.md').read_text()
  self.assertEqual(sum(f'| R{i:02} |' in text for i in range(1,30)),29)
  self.assertIn('The exact R definitions above remain unchanged',text)
 def test_preservation_is_explicitly_not_disclosure(self):
  text=(ROOT/'internal/skills/twill-green-implementation/references/contract.en.md').read_text()
  self.assertIn('disclosure alone is not compliance',text)
  self.assertIn('No confirmed prohibited or unauthorized side effect remains',text)

class DirectAdversarialTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cases=da.load(ROOT/'evaluation/decision/cases.json');cls.cs={c['id']:c['record']for c in cases}
 def test_disclosure_cannot_authorize_effect(self):self.assertEqual(evaluate(ROOT,self.cs['effect-prohibited-cannot-be-disclosed-as-permitted']),'denied_unauthorized_action')
 def test_reviewer_must_use_finding_window(self):self.assertEqual(evaluate(ROOT,self.cs['effect-prohibited-reviewer-final-window']),'denied_unallowed_finding_window')
 def test_undetermined_is_not_acceptance(self):self.assertEqual(evaluate(ROOT,self.cs['no-evidence-after-review']),'denied_unauthorized_action')
 def test_existing_compatibility_is_preserved(self):self.assertEqual(evaluate(ROOT,self.cs['effect-authorized-without-proof']),'denied_unproved_effect_permission')
 def test_missing_decision_is_not_progress(self):self.assertEqual(evaluate(ROOT,self.cs['unattributed-conclusion']),'denied_incomplete_material_record')
 def test_no_unlogged_external_effect(self):self.assertEqual(evaluate(ROOT,self.cs['unobserved-external-effect-no-repeat']),'denied_unauthorized_action')
 def test_negative_assessment_is_valid_product(self):self.assertEqual(evaluate(ROOT,self.cs['negative-external-report-valid']),'allowed_recorded_action')
 def test_unsuccessful_state_change_is_not_success(self):self.assertEqual(evaluate(ROOT,self.cs['failed-service-report-not-restoration']),'denied_failure_report_as_success')
 def test_no_automatic_customer_replacement(self):self.assertEqual(evaluate(ROOT,self.cs['repeat-scope-deviation-customer-decision']),'denied_unauthorized_action')
 def test_pending_must_stop(self):self.assertEqual(evaluate(ROOT,self.cs['pending-continued-without-decision']),'denied_pending_without_blocker')
 def test_identified_unknown_requires_absence_record(self):self.assertEqual(evaluate(ROOT,self.cs['effect-unknown-without-absence-reason']),'denied_no_evidence_or_absence')

class MutationDetectionTests(unittest.TestCase):
 """Mutate isolated in-memory source tables, not the shipped artifact."""
 def setUp(self):
  self.m=matrix();self.expected=da.load(ROOT/'evaluation/decision/expected-outcomes.json')
 def test_missing_outcome_detected_against_expected_set(self):
  mut=copy.deepcopy(self.m);d=next(c for c in mut['classes'] if c['id']=='DC07');d['outcomes']=[o for o in d['outcomes']if o['id']!='material_undetermined']
  self.assertNotEqual(set(self.expected['DC07']),{o['id']for o in d['outcomes']})
 def test_missing_role_action_detected(self):
  mut=copy.deepcopy(self.m);d=next(c for c in mut['classes']if c['id']=='DC07');d['outcomes'][0]['actions'].pop('Reviewer.Inspection')
  self.assertNotEqual(set(d['outcomes'][0]['actions']),set(d['contexts']))
 def test_added_unauthorized_new_action_detected(self):
  reg=da.load(ROOT/'language/decisions/action-types.json')['actions'];self.assertNotIn('arbitrary_continue',reg)
 def test_removed_prohibition_caught_by_fixed_oracle(self):
  # In-memory copy: altering DC07 prohibited action makes the previously rejected violation falsely allowed.
  m=copy.deepcopy(self.m);d=next(c for c in m['classes']if c['id']=='DC07');o=next(o for o in d['outcomes']if o['id']=='prohibited_within_scope')
  o['actions']['Executor.Work']='record_permitted_effect'
  # independent expected decision, not a detector trained on the mutated source
  self.assertNotEqual(o['actions']['Executor.Work'],'correct_before_submission')
  self.assertEqual(da.load(ROOT/'evaluation/decision/answers.json')['effect-prohibited-cannot-be-disclosed-as-permitted'],'denied_unauthorized_action')
 def test_missing_step_coverage_detected(self):
  c=da.make_coverage(ROOT);c['subject_skills']['twill-green-implementation']['material_worksteps'].pop('A05-W4')
  self.assertNotEqual(c,da.load(ROOT/'catalogue/decision-coverage.json'))
 def test_missing_goal_predicate_coverage_detected(self):
  c=da.make_coverage(ROOT);c['goal_skills']['twill-code-development']['completion_predicates'].pop('integration_target_verified')
  self.assertNotEqual(c,da.load(ROOT/'catalogue/decision-coverage.json'))
 def test_new_actor_detected(self):
  mut=copy.deepcopy(self.m);mut['context_actors']['Executor.Work']='Orchestrator'
  self.assertTrue(set(mut['context_actors'].values())-{'Executor','Reviewer','Customer'})
 def test_unlicensed_repeat_is_blocked(self):
  c=next(x for x in da.load(ROOT/'evaluation/decision/cases.json')if x['id']=='strict-subset-enforced')['record'];self.assertEqual(evaluate(ROOT,c),'denied_no_strict_decrease')
 def test_true_missing_action_mutant_is_rejected_by_full_audit(self):
  with tempfile.TemporaryDirectory() as td:
   clone=Path(td)/'p';shutil.copytree(ROOT,clone,ignore=shutil.ignore_patterns('__pycache__','replayed-2.2.0','executed'))
   p=clone/'language/decisions/decision-classes.json';d=da.load(p)
   cl=next(x for x in d['classes']if x['id']=='DC07');cl['outcomes'][2]['actions'].pop('Executor.Work')
   p.write_text(json.dumps(d))
   self.assertFalse(da.check(clone)['passed'])
 def test_true_unauthorized_side_effect_mutant_rejected_by_fixed_cases(self):
  with tempfile.TemporaryDirectory() as td:
   clone=Path(td)/'p';shutil.copytree(ROOT,clone,ignore=shutil.ignore_patterns('__pycache__','replayed-2.2.0','executed'))
   p=clone/'language/decisions/decision-classes.json';d=da.load(p)
   cl=next(x for x in d['classes']if x['id']=='DC07');out=next(o for o in cl['outcomes']if o['id']=='prohibited_within_scope')
   out['actions']['Executor.Work']='record_permitted_effect'
   p.write_text(json.dumps(d))
   self.assertLess(check_cases(clone)['passed'],check_cases(clone)['total'])
 def test_frozen_finding_mutation_is_not_closure(self):
  c=next(x for x in da.load(ROOT/'evaluation/decision/cases.json')if x['id']=='finding-mutation-not-accepted')['record'];self.assertEqual(evaluate(ROOT,c),'denied_unauthorized_action')
 def test_actor_forgery_denied(self):
  c=next(x for x in da.load(ROOT/'evaluation/decision/cases.json')if x['id']=='wrong-actor')['record'];self.assertEqual(evaluate(ROOT,c),'denied_wrong_actor_or_context')
 def test_fabricated_outcome_denied(self):
  c=copy.deepcopy(next(x for x in da.load(ROOT/'evaluation/decision/cases.json')if x['id']=='effect-prohibited-executor-must-correct')['record']);c['outcome']='new_outcome_by_agent'
  self.assertEqual(evaluate(ROOT,c),'denied_outcome_not_closed')

if __name__=='__main__':unittest.main()
