"""Adversarial guards for bundled A06 tool references; synthetic inputs only."""
from __future__ import annotations
import copy,hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from tool_evidence import errors,guard_tool_receipt
from validate_tooling import catalogue_errors,artifact_errors
from check_decision_cases import evaluate


def receipt(outcome='improvement_verified'):
    new=outcome=='improvement_verified'
    def side(state):return {'status':'observed','coverage':'complete','source_state_id':state,
                             'raw_report_ref':{'path':'raw/tool.json','sha256':'f'*64}}
    return {'schema':'twill-refactoring-tool-evidence-v1','operator_profile_ref':'raw/profile.json',
      'operator_profile_sha256':'e'*64,'boundary_ref':'raw/boundary.json',
      'baseline_state_id':'base','candidate_state_id':'cand' if new else 'base',
      'required_tool_ids':['import-linter','sonarqube'],'architecture_new_violation':False,
      'tools':[{'id':name,'actual_version':'fixture-1','configuration_sha256':'d'*64,
                'baseline':side('base'),'candidate':side('cand' if new else 'base')}
              for name in ['import-linter','sonarqube']]}

class ToolingTests(unittest.TestCase):
    def test_registry_consistent(self):self.assertEqual(catalogue_errors(ROOT),[])
    def test_full_inventory(self):
        d=json.loads((ROOT/'tooling/analyzers.json').read_text());self.assertEqual(len(d['tools']),11)
        self.assertEqual(sum(len(t['metrics']) for t in d['tools']),30)
    def test_internal_skill_present(self):
        self.assertTrue((ROOT/'internal/skills/twill-refactoring/SKILL.md').is_file())
        self.assertFalse((ROOT/'discoverable-goals/twill-refactoring/SKILL.md').exists())
    def test_declared_comparable_fixture(self):self.assertEqual(errors(receipt(),'improvement_verified'),[])
    def test_empty_profile_rejected(self):
        x=receipt();x['required_tool_ids']=[];self.assertTrue(errors(x,'improvement_verified'))
    def test_omitted_required_provider(self):
        x=receipt();x['tools'].pop();self.assertTrue(errors(x,'improvement_verified'))
    def test_failed_provider_not_replaced_by_manual(self):
        x=receipt();x['tools'][0]['baseline']['status']='failed'
        self.assertEqual(guard_tool_receipt(x,'improvement_verified'),'denied_refactoring_tools_undetermined')
    def test_unavailable_candidate_blocks_improvement(self):
        x=receipt();x['tools'][1]['candidate']['status']='unavailable';self.assertTrue(errors(x,'improvement_verified'))
    def test_wrong_source_detected(self):
        x=receipt();x['tools'][0]['candidate']['source_state_id']='stale';self.assertTrue(errors(x,'improvement_verified'))
    def test_missing_coverage_detected(self):
        x=receipt();x['tools'][1]['baseline']['coverage']='partial';self.assertTrue(errors(x,'improvement_verified'))
    def test_missing_raw_digest_detected(self):
        x=receipt();x['tools'][1]['baseline']['raw_report_ref'].pop('sha256');self.assertTrue(errors(x,'improvement_verified'))
    def test_bad_ruleset_detected(self):
        x=receipt();x['tools'][0]['configuration_sha256']='bad';self.assertTrue(errors(x,'improvement_verified'))
    def test_architecture_violation_not_offset_by_score(self):
        x=receipt();x['architecture_new_violation']=True;self.assertTrue(errors(x,'improvement_verified'))
    def test_no_opportunity_wrong_revision(self):
        x=receipt('no_justified_opportunity');x['candidate_state_id']='different';self.assertTrue(errors(x,'no_justified_opportunity'))
    def test_missing_tool_refusal_in_actual_decision_guard(self):
        original=json.loads((ROOT/'evaluation/refactoring/declared-records.json').read_text())['records']
        template=next(c['record'] for c in json.loads((ROOT/'evaluation/decision/cases.json').read_text())
                      if c['record']['class_id']=='DC29' and c['record']['outcome']=='improvement_verified')
        record=copy.deepcopy(template);record['refactoring']=copy.deepcopy(original['improvement_verified'])
        self.assertEqual(evaluate(ROOT,record),'denied_refactoring_tools_undetermined')
        record['refactoring']['tool_evidence']=receipt()
        self.assertEqual(evaluate(ROOT,record),'allowed_recorded_action')
    def test_actual_bytes_required_by_external_receipt_checker(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'raw').mkdir()
            x=receipt()
            profile=root/'raw/profile.json'
            profile.write_text(json.dumps({'schema':'twill-refactoring-operator-profile-v1',
                'required_tools':[{'id':t['id'],'required':True,'version':t['actual_version'],
                                   'configuration_sha256':t['configuration_sha256']} for t in x['tools']],
                'baseline_state_id':x['baseline_state_id'], 'candidate_state_id':x['candidate_state_id'],
                'boundary_ref':x['boundary_ref']}))
            report=root/'raw/tool.json';report.write_text('{"simulated":true}')
            x['operator_profile_sha256']=hashlib.sha256(profile.read_bytes()).hexdigest()
            for t in x['tools']:
                for side in ('baseline','candidate'):
                    t[side]['raw_report_ref']['sha256']=hashlib.sha256(report.read_bytes()).hexdigest()
            self.assertEqual(artifact_errors(root,x,'improvement_verified'),[])
            report.write_text('changed')
            self.assertTrue(artifact_errors(root,x,'improvement_verified'))
    def test_receipt_cannot_bypass_approved_operator_set(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'raw').mkdir()
            x=receipt();policy={'schema':'twill-refactoring-operator-profile-v1',
                  'required_tools':[{'id':'sonarqube','required':True,'version':'fixture-1',
                      'configuration_sha256':'d'*64}],
                  'baseline_state_id':'base','candidate_state_id':'cand','boundary_ref':'raw/boundary.json'}
            profile=root/'raw/profile.json';profile.write_text(json.dumps(policy))
            report=root/'raw/tool.json';report.write_text('[]')
            x['operator_profile_sha256']=hashlib.sha256(profile.read_bytes()).hexdigest()
            for t in x['tools']:
                for side in ('baseline','candidate'):
                    t[side]['raw_report_ref']['sha256']=hashlib.sha256(report.read_bytes()).hexdigest()
            self.assertTrue(any('different tool set' in issue for issue in artifact_errors(root,x,'improvement_verified')))
    def test_source_skill_hashes_untouched_except_refactoring(self):
        p=ROOT/'provenance/unchanged-skills-3.0.0.json'
        if not p.is_file():self.skipTest('Built after final release snapshot')
        data=json.loads(p.read_text())
        for name,digest in data['skill_sha256'].items():
            self.assertEqual(hashlib.sha256((ROOT/name).read_bytes()).hexdigest(),digest,name)

if __name__=='__main__':unittest.main()
