"""New focused evidence guards and adversarial checks. Not independent AI review."""
from pathlib import Path
import copy,hashlib,json,sys,unittest
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
from refactoring_checks import guard,assessment_errors,DIMENSIONS
from tool_evidence import errors as tool_errors
from check_decision_cases import evaluate
from compare_refactoring_policy import compare

def load(path):return json.loads((ROOT/path).read_text())

class RefactoringEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.facts=load('evaluation/refactoring/declared-records.json')['records']
        cls.dc=next(c for c in load('language/decisions/decision-classes.json')['classes']if c['id']=='DC29')
        cls.base=next(c['record']for c in load('evaluation/decision/cases.json')if c['record']['class_id']=='DC29')
    def record(self,outcome,context='Executor.Work'):
        r=copy.deepcopy(self.base);o=next(o for o in self.dc['outcomes']if o['id']==outcome)
        r.update(outcome=outcome,context=context,actor=context.split('.')[0],action=o['actions'][context],refactoring=copy.deepcopy(self.facts[outcome]));r['refactoring']['tool_evidence']=self.fake_tool_receipt(outcome);return r
    @staticmethod
    def fake_tool_receipt(outcome):
        # Synthetic structural fixture only; not evidence of a real analyzer run.
        same=outcome!='improvement_verified'
        def obs(state):
            return {'status':'observed','coverage':'complete','source_state_id':state,
                    'raw_report_ref':{'path':'fixture/synthetic-report.json','sha256':'d'*64}}
        return {'schema':'twill-refactoring-tool-evidence-v1','operator_profile_ref':'fixture/operator-profile.json',
                'operator_profile_sha256':'a'*64,'boundary_ref':'fixture/boundary.json',
                'baseline_state_id':'baseline-test','candidate_state_id':'baseline-test' if same else 'candidate-test',
                'required_tool_ids':['import-linter'],'architecture_new_violation':False,
                'tools':[{'id':'import-linter','actual_version':'fixture 1.0','configuration_sha256':'b'*64,
                    'baseline':obs('baseline-test'),'candidate':obs('baseline-test' if same else 'candidate-test')}]}
    def test_all_13_outcomes_in_both_roles(self):
        self.assertEqual(len(self.dc['outcomes']),13)
        for o in self.dc['outcomes']:
            for ctx in self.dc['contexts']:
                with self.subTest(outcome=o['id'],role=ctx):self.assertEqual(evaluate(ROOT,self.record(o['id'],ctx)),'allowed_recorded_action')
    def test_no_assessment_is_not_skip(self):
        r=self.record('no_justified_opportunity');r.pop('refactoring');self.assertEqual(evaluate(ROOT,r),'denied_refactoring_evidence_missing')
    def test_nine_dimensions_required(self):
        r=self.record('no_justified_opportunity');r['refactoring']['assessment']['dimensions'].pop('coupling_direction');self.assertEqual(evaluate(ROOT,r),'denied_refactoring_assessment_unproved')
    def test_empty_unsupported_row_is_not_evidence(self):
        r=self.record('no_justified_opportunity');r['refactoring']['assessment']['dimensions']['change_locality']['source_refs']=[];self.assertEqual(evaluate(ROOT,r),'denied_refactoring_assessment_unproved')
    def test_unknown_cannot_be_skip(self):
        r=self.record('no_justified_opportunity');r['refactoring']['assessment']['dimensions']['control_complexity']['status']='undetermined';self.assertEqual(evaluate(ROOT,r),'denied_refactoring_assessment_unproved')
    def test_actionable_candidate_blocks_skip(self):
        r=self.record('no_justified_opportunity');r['refactoring']['assessment']['candidates']=copy.deepcopy(self.facts['actionable_opportunity']['assessment']['candidates']);self.assertEqual(evaluate(ROOT,r),'denied_refactoring_actionable_skip')
    def test_unsupported_candidate_rejection(self):
        r=self.record('no_justified_opportunity');r['refactoring']['assessment']['candidates']=[{'disposition':'not_worthwhile'}];self.assertEqual(evaluate(ROOT,r),'denied_refactoring_assessment_unproved')
    def test_analyzer_absence_does_not_imply_no_opportunity(self):
        r=self.record('assessment_undetermined');self.assertEqual(evaluate(ROOT,r),'allowed_recorded_action');r['outcome']='no_justified_opportunity';r['action']='record_authorized_nonapplication';self.assertNotEqual(evaluate(ROOT,r),'allowed_recorded_action')
    def test_missing_preservation_blocks_transformation(self):
        r=self.record('actionable_opportunity');r['refactoring']['preservation_sufficient']=False;self.assertEqual(evaluate(ROOT,r),'denied_refactoring_preservation_unproved')
    def test_qualitative_no_timing_required(self):
        r=self.record('improvement_verified');self.assertNotIn('timing',r['refactoring']);self.assertEqual(evaluate(ROOT,r),'allowed_recorded_action')
    def test_multiple_related_edits_are_one_attempt(self):
        r=self.record('improvement_verified');r['refactoring']['incremental_edits']=7;self.assertEqual(evaluate(ROOT,r),'allowed_recorded_action')
    def test_second_attempt_not_improvement(self):
        r=self.record('improvement_verified');r['refactoring']['attempt_count']=2;self.assertEqual(evaluate(ROOT,r),'denied_refactoring_hypothesis_unproved')
    def test_criterion_changed_is_not_success(self):
        r=self.record('improvement_verified');r['refactoring']['criterion_fixed_before_change']=False;self.assertEqual(evaluate(ROOT,r),'denied_refactoring_hypothesis_unproved')
    def test_hidden_complexity_no_boundary_comparison(self):
        r=self.record('improvement_verified');r['refactoring']['whole_boundary_compared']=False;self.assertEqual(evaluate(ROOT,r),'denied_refactoring_improvement_unproved')
    def test_changed_expectations_block_success(self):
        r=self.record('improvement_verified');r['refactoring']['expectations_unchanged']=False;self.assertEqual(evaluate(ROOT,r),'denied_refactoring_improvement_unproved')
    def test_broken_behavior_is_not_improved(self):
        r=self.record('improvement_verified');r['refactoring']['preservation']='refuted';self.assertEqual(evaluate(ROOT,r),'denied_refactoring_improvement_unproved')
    def test_unknown_benefit_is_not_improved(self):
        r=self.record('improvement_verified');r['refactoring']['benefit']='undetermined';self.assertEqual(evaluate(ROOT,r),'denied_refactoring_improvement_unproved')
    def test_no_fake_restoration(self):
        r=self.record('attempt_failed_reverted');r['refactoring']['baseline_restored']=False;self.assertEqual(evaluate(ROOT,r),'denied_refactoring_restoration_unproved')
    def test_wrong_effective_source(self):
        r=self.record('no_justified_opportunity');r['refactoring']['effective_source_ref']='broken';self.assertEqual(evaluate(ROOT,r),'denied_refactoring_wrong_unchanged_source')
    def test_no_role_forgery(self):
        r=self.record('improvement_verified','Reviewer.Inspection');r['actor']='Executor';self.assertEqual(evaluate(ROOT,r),'denied_wrong_actor_or_context')
    def test_pending_does_not_allow_work(self):
        r=self.record('actionable_opportunity');r.update(action_status='pending',pending_actor_ref='reviewer',pending_reason='plan decision',continued_dependently=True);self.assertEqual(evaluate(ROOT,r),'denied_pending_without_blocker')
    def test_old_and_revised_comparison(self):
        r=compare(ROOT);self.assertEqual(r['passed'],6)
    def test_original_behavior_files_frozen(self):
        p=ROOT/'evaluation/refactoring/fixtures/H-real-calculator';before={x.name:hashlib.sha256(x.read_bytes()).hexdigest()for x in (p/'before/tests').glob('*.py')};after={x.name:hashlib.sha256(x.read_bytes()).hexdigest()for x in (p/'after/tests').glob('*.py')};self.assertEqual(before,after)
    def test_no_new_skill_or_public_refactoring(self):
        self.assertEqual(len(list((ROOT/'internal/skills').glob('*/SKILL.md'))),23)
        text=(ROOT/'internal/skills/twill-refactoring/SKILL.md').read_text();self.assertIn('disable-model-invocation: true',text)
    def test_ast_counter_is_not_declared_quality_oracle(self):
        self.assertIn('not maintainability proof',(ROOT/'tools/run_refactoring_cases.py').read_text())

if __name__=='__main__':unittest.main()
