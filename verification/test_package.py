"""Tests of package tools and declared decisions, not independent AI behavior."""
from pathlib import Path
import copy,json,shutil,sys,tempfile,unittest
from urllib.parse import unquote
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import package_check as pc
from policy_checks import understanding,residual,data_graph,policy
from evaluate_cases import run,evaluate
from install_entries import install

class PackageTests(unittest.TestCase):
    def test_structure(self):self.assertTrue(pc.validate(ROOT)['passed'])
    def test_counts(self):
        r=pc.validate(ROOT)['counts'];self.assertEqual((r['discoverable_goals'],r['internal_skills'],r['new_subjects'],r['mapped_poise_nodes']),(21,23,12,143))
    def test_catalogue_matches_files(self):
        c=pc.read(ROOT/'catalogue/goals.json');self.assertEqual({x['name']for x in c['goals']+c['public_workflows']},{p.parent.name for p in ROOT.glob('discoverable-goals/*/SKILL.md')})
    def test_arbitrary_work_is_public_without_a_native_goal(self):
        c=pc.read(ROOT/'catalogue/goals.json')
        self.assertEqual(len(c['goals']),20)
        self.assertEqual(c['public_workflows'],[{'name':'twill-any-work','name_ru':'Произвольная деятельность','skill_ref':'../discoverable-goals/twill-any-work/SKILL.md','processing_skill_ref':'../internal/skills/twill-activity/SKILL.md'}])
        self.assertIn('twill-any-work',{x['name']for x in pc.discover(ROOT)})
        self.assertNotIn('twill-activity',{x['name']for x in pc.discover(ROOT)})
    def test_current_release_bodies_pinned(self):
        items=pc.read(ROOT/'provenance/preserved-files.json');items=[x for x in items if x['verification_mode'].startswith('body-identical')]
        self.assertEqual(len(items),11)  # Current pins include all migrated original skills; source deltas are in the change manifest.
        for x in items:self.assertEqual(pc.body_digest(ROOT/x['destination']),x['twill_body_sha256'])
    def test_all_source_goals_mapped(self):
        rows=pc.read(ROOT/'provenance/poise-stage-mapping.json');self.assertEqual(len({r['goal_type']for r in rows}),13)
        self.assertEqual(sum(r['classification']=='Twill operation'for r in rows),61)
    def test_new_algorithms_are_complete_records(self):
        for n in pc.read(ROOT/'catalogue/new-subject-names.json'):
            d=pc.read(ROOT/'internal/skills'/n/'subject.json')
            self.assertGreaterEqual(len(d['work_steps']),5);self.assertGreaterEqual(len(d['questions']),4)
            self.assertEqual(len(d['gates']),4)
    def test_factual_policy_in_every_public_goal(self):
        for p in ROOT.glob('discoverable-goals/*/SKILL.md'):
            self.assertIn('without writing new code',p.read_text());self.assertIn('Customer may be honestly mistaken',p.read_text())
    def test_answer_keys_separate(self):
        cases=pc.read(ROOT/'evaluation/inputs/cases.json');ans=pc.read(ROOT/'evaluation/expected/answers.json')
        self.assertEqual(set(ans),{c['id']for c in cases});self.assertTrue(all('expected'not in c for c in cases))
    def test_all_decision_cases(self):
        r=run(ROOT);self.assertEqual(r['passed'],r['total']);self.assertGreaterEqual(r['total'],87)

class RouteTests(unittest.TestCase):
    def setUp(self):self.w=pc.read(ROOT/'discoverable-goals/twill-code-development/workflow.json')
    def test_integration_is_last_subject_without_optional_release(self):
        s=pc.selected_steps(self.w,dict(publish=False,adopt=False));self.assertEqual(s[-1]['subject'],'twill-integration');self.assertEqual(len(s),8)
    def test_publication_and_adoption_explicit(self):self.assertEqual(len(pc.selected_steps(self.w,dict(publish=True,adopt=True))),10)
    def test_publish_only(self):self.assertEqual(pc.selected_steps(self.w,dict(publish=True,adopt=False))[-1]['subject'],'twill-publication')
    def test_adopt_without_publish_has_external_release(self):
        o=dict(publish=False,adopt=True);self.assertIn('published_release_ref',pc.route_inputs(self.w,o));self.assertEqual(pc.route_errors(self.w,o),[])
    def test_missing_options_requires_clarification(self):
        with self.assertRaises(ValueError):pc.selected_steps(self.w,{})
    def test_string_false_is_not_boolean(self):
        with self.assertRaises(ValueError):pc.selected_steps(self.w,dict(publish='false',adopt=False))
    def test_single_activity_routes_real(self):
        for n in ['twill-write-documentation','twill-design-solution','twill-deploy-release','twill-understand-software','twill-restore-service','twill-migrate-data','twill-retire-software','twill-verify-result']:
            w=pc.read(ROOT/'discoverable-goals'/n/'workflow.json');self.assertEqual(len(w['steps']),1);self.assertEqual(pc.route_errors(w,{}),[])
    def test_integration_not_claimed_by_old_tests(self):
        c={'kind':'goal_completion','goal_skill':'twill-code-development','facts':{k:True for k in self.w['completion_predicates']}}
        c['facts'].update(options={'publish':False,'adopt':False},integration_target_verified=False);self.assertEqual(evaluate(ROOT,c),'not_supported')
    def test_selected_publication_must_have_evidence(self):
        c={'kind':'goal_completion','goal_skill':'twill-code-development','facts':{k:True for k in self.w['completion_predicates']}};c['facts']['options']={'publish':True,'adopt':False}
        self.assertEqual(evaluate(ROOT,c),'not_supported')
    def test_circular_input_detected(self):
        d=copy.deepcopy(self.w);d['steps'][0]['requires'].append('candidate');self.assertTrue(pc.route_errors(d,dict(publish=False,adopt=False)))

class FactTests(unittest.TestCase):
    def fact(self,**kw):
        x={'kind':'fact','used_as_premise':True,'new_code_written':False,'evidence_resolvable':True,'applicable_now':True};x.update(kw);return x
    def basis(self,c):return dict(to_be_clear=True,as_is_boundary_clear=True,gap_clear=True,material_conflict=False,claims=[c])
    def test_customer_assertion_not_evidence(self):self.assertEqual(understanding(self.basis(self.fact(customer_confirmed=True))),'verify_fact_not_customer_assurance')
    def test_previous_verified_work_reused(self):self.assertEqual(understanding(self.basis(self.fact(verified_task_record='T/prior',recorded_verified=True))),'basis_supported_by_declared_evidence')
    def test_unverified_previous_summary_not_reused(self):self.assertEqual(understanding(self.basis(self.fact(verified_task_record='T/prior',recorded_verified=False))),'verify_fact_not_customer_assurance')
    def test_stale_prior_evidence(self):self.assertEqual(understanding(self.basis(self.fact(verified_task_record='T/prior',recorded_verified=True,applicable_now=False))),'verify_affected_fact')
    def test_existing_run_is_allowed(self):self.assertEqual(understanding(self.basis(self.fact(independent_observation=True,method='existing_command'))),'basis_supported_by_declared_evidence')
    def test_new_inline_probe_is_not_allowed(self):self.assertEqual(understanding(self.basis(self.fact(independent_observation=True,method='new_python_probe',new_code_written=True))),'method_not_allowed')
    def test_normative_customer_goal_has_different_basis(self):self.assertEqual(understanding(self.basis({'kind':'normative','decision_source':'T/customer'})),'basis_supported_by_declared_evidence')
    def test_unknown_research_answer_not_circular_gate(self):self.assertEqual(understanding(self.basis({'kind':'fact','used_as_premise':False})),'basis_supported_by_declared_evidence')
    def test_conflict_always_resolved(self):
        x=self.basis(self.fact(independent_observation=True,method='config_read'));x['material_conflict']=True;self.assertEqual(understanding(x),'clarify_before_dependent_work')

class DecisionTests(unittest.TestCase):
    def test_residual_strict_subset_not_just_count(self):self.assertEqual(residual(dict(before=['F2'],after=['F1'],same_meaning=True,prior_closures_valid=False)),'deny_repeat')
    def test_reopened_findings_denied(self):self.assertEqual(policy('window',dict(used=2,correction_review=False)),'deny')
    def test_negative_assessment_can_succeed(self):self.assertEqual(policy('external_verdict',dict(capture_complete=True,verdict='not_satisfied',uncertainty_permitted=True)),'report_can_be_accepted_not_subject')
    def test_docs_do_not_need_code_changes(self):self.assertEqual(policy('documentation',dict(document_goal=True,task_code_changed=False)),'document_required')
    def test_uncertain_effect_not_reapplied(self):self.assertEqual(policy('external_effect',dict(state='unknown')),'observe_before_repeat')
    def test_repeated_deviation_needs_customer(self):self.assertEqual(policy('deviation',dict(repeated=True)),'CustomerDecision_required')
    def test_sprint_cycle_rejected(self):self.assertEqual(data_graph(dict(ids=['a','b'],edges=[['a','b'],['b','a']])),'invalid_graph')
    def test_version_update_does_not_authorize_oracle_change(self):self.assertEqual(policy('metadata',dict(authorized_release=True,behavior_changed=True,fixture_matches_designated_version=True)),'not_authorized')

class InstallationTests(unittest.TestCase):
    def test_discovery_scans_both_roots(self):
        found=pc.discover(ROOT);self.assertEqual(len(found),21);self.assertFalse(any(x['name']=='twill-activity'for x in found))
    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory()as td:
            target=Path(td)/'skills';self.assertEqual(len(install(ROOT,target,False)),21);self.assertFalse(target.exists())
    def test_install_public_entries_resolve(self):
        with tempfile.TemporaryDirectory(prefix='cal path ')as td:
            rows=install(ROOT,Path(td)/'skills',True);self.assertEqual(len(list(Path(td).rglob('SKILL.md'))),21)
            for r in rows:
                self.assertTrue((Path(r['entry']).parent/unquote(r['relative_reference'])).resolve().is_file())
                self.assertFalse(pc.frontmatter(Path(r['entry']))['disable-model-invocation'])
    def test_install_idempotent(self):
        with tempfile.TemporaryDirectory()as td:
            a=install(ROOT,Path(td),True);b=install(ROOT,Path(td),True);self.assertTrue(all(x['already_matching']for x in b))
    def test_foreign_entry_not_overwritten(self):
        with tempfile.TemporaryDirectory()as td:
            p=Path(td)/'twill-code-development/SKILL.md';p.parent.mkdir();p.write_text('foreign')
            with self.assertRaises(FileExistsError):install(ROOT,Path(td),True)
            self.assertEqual(p.read_text(),'foreign');self.assertEqual(len(list(Path(td).rglob('SKILL.md'))),1)

class MutationTests(unittest.TestCase):
    def setUp(self):self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)/'package';shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns('__pycache__'))
    def tearDown(self):self.temp.cleanup()
    def edit(self,p,fn):
        x=self.root/p;x.write_text(fn(x.read_text()));return x
    def test_missing_public_workflow_detected(self):
        self.edit('catalogue/goals.json',lambda s:json.dumps({k:v for k,v in json.loads(s).items()if k!='public_workflows'}))
        self.assertIn('Missing public workflow catalogue',pc.validate(self.root)['errors'])
    def test_wrong_processing_skill_detected(self):
        self.edit('catalogue/goals.json',lambda s:s.replace('../internal/skills/twill-activity/SKILL.md','../internal/skills/twill-profiling/SKILL.md'))
        self.assertFalse(pc.validate(self.root)['passed'])
    def test_unlisted_public_workflow_detected(self):
        self.edit('catalogue/goals.json',lambda s:s.replace('"twill-any-work"','"twill-unlisted-work"'))
        self.assertIn('Public entry catalogue differs from discovery',pc.validate(self.root)['errors'])
    def test_hidden_flag_is_mechanism(self):
        self.edit('internal/skills/twill-activity/SKILL.md',lambda s:s.replace('disable-model-invocation: true','disable-model-invocation: false'))
        with self.assertRaises(ValueError):pc.discover(self.root)
    def test_missing_internal_flag_detected(self):
        self.edit('internal/skills/twill-profiling/SKILL.md',lambda s:s.replace('disable-model-invocation: true\n',''))
        with self.assertRaises(ValueError):pc.discover(self.root)
    def test_public_accidentally_hidden(self):
        self.edit('discoverable-goals/twill-review-result/SKILL.md',lambda s:s.replace('disable-model-invocation: false','disable-model-invocation: true'))
        with self.assertRaises(ValueError):pc.discover(self.root)
    def test_broken_dependency(self):
        (self.root/'internal/skills/twill-data-migration/SKILL.md').unlink();self.assertFalse(pc.validate(self.root)['passed'])
    def test_stale_reference(self):
        self.edit('internal/skills/twill-external-assessment/SKILL.md',lambda s:s+'\nChanged\n');self.assertFalse(pc.validate(self.root)['passed'])
    def test_changed_original_body(self):
        self.edit('internal/skills/twill-red-tests/SKILL.md',lambda s:s+'\nWeaken oracle.\n');self.assertFalse(pc.validate(self.root)['passed'])
    def test_unknown_future_input(self):
        p=self.root/'discoverable-goals/twill-design-solution/workflow.json';w=pc.read(p);w['steps'][0]['requires'].append('unproduced');p.write_text(json.dumps(w));self.assertFalse(pc.validate(self.root)['passed'])
    def test_missing_gate(self):
        p=self.root/'discoverable-goals/twill-restore-service/bindings/restore.json';w=pc.read(p);del w['four_gates']['Execution.DoR'];p.write_text(json.dumps(w));self.assertFalse(pc.validate(self.root)['passed'])
    def test_copied_source_corruption(self):
        self.edit('provenance/poise/config/catalogue/workflow-templates/design.json',lambda s:s.replace('detailed_design','detailed_desigX',1));self.assertFalse(pc.validate(self.root)['passed'])
    def test_missing_fact_policy(self):
        self.edit('discoverable-goals/twill-migrate-data/SKILL.md',lambda s:s.replace('**without writing new code**','with any probe'))
        self.assertFalse(pc.validate(self.root)['passed'])

if __name__=='__main__':unittest.main()
