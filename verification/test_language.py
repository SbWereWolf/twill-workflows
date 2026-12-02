"""Current canonical edition checks and explicit rejection of compatibility paths.
Not an independent semantic review of an LLM.
"""
from pathlib import Path
import unittest,sys,json,shutil,tempfile
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
import language_audit as la

class CurrentLanguageTests(unittest.TestCase):
 def test_current_package(self):
  r=la.scan(ROOT);self.assertTrue(r['passed'],r['errors']);self.assertEqual(r['counts']['skills'],43)
 def test_original_archive_identity_recorded(self):
  d=la.load(ROOT/'verification/language-source-anchors.json');self.assertEqual(d['source_sha256'],'ba17caf6f26ad02705fd1bef48d0fb5be4a3724eda1944123a504076c9a2855c')
 def test_all_roles_and_phases_stable(self):
  m=la.load(ROOT/'language/LANGUAGE-MANIFEST.json');self.assertEqual(m['roles'],['Customer','Executor','Reviewer','Harness']);self.assertEqual(m['phase_kinds'],['Preparation','Execution'])
 def test_no_alias_path_exists(self):
  self.assertTrue(all(not(ROOT/p).exists()for p in la.FORMER))
 def test_records_declare_current_language(self):
  ps=list((ROOT/'language/records').glob('*.json'));self.assertEqual(len(ps),10)
  for p in ps:self.assertEqual(la.record_language_errors(la.load(p),ROOT),[])
 def test_old_record_not_accepted(self):
  self.assertTrue(la.record_language_errors({'language_version':'1.1.0'},ROOT))
 def test_missing_record_binding_not_assumed(self):self.assertTrue(la.record_language_errors({},ROOT))
 def test_obsolete_field_not_accepted(self):
  d=la.load(ROOT/'language/records/result.json');d['cal_result']='old';self.assertTrue(la.record_language_errors(d,ROOT))
 def test_doR_is_not_admission(self):
  t=(ROOT/'language/USAGE.en.md').read_text();self.assertIn('`DefinitionOfReady` is a set of entry conditions; `Admission`',t)
 def test_customer_decision_is_not_general_consent(self):
  t=(ROOT/'language/TERMS.en.md').read_text();self.assertIn('not every clarification, Goal choice, permission or schedule decision',t)
 def test_handoff_has_notice_not_mandatory_ack(self):
  t=(ROOT/'language/EVENTS.en.md').read_text();self.assertIn('actually sent notice',t);self.assertIn('not recipient acknowledgement',t)
 def test_finite_corrections_not_time_guarantee(self):
  self.assertIn('do not guarantee finite time inside Work',(ROOT/'language/LIFECYCLE.en.md').read_text())
 def test_delivery_separate_from_integration(self):
  t=(ROOT/'discoverable-goals/twill-code-development/binding.en.md').read_text();self.assertIn('integration completes the selected subject sequence; Task completion still requires verified delivery',t)
 def test_twenty_goals_not_language_catalogue(self):
  self.assertIn('One or more cohesive Results; no universal count',(ROOT/'language/MODEL.en.md').read_text())

class LanguageMutations(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.r=Path(self.tmp.name)/'work';shutil.copytree(ROOT,self.r,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
 def tearDown(self):self.tmp.cleanup()
 def rejected(self):self.assertFalse(la.scan(self.r)['passed'])
 def test_old_definition_cannot_be_reintroduced(self):
  p=self.r/'internal/skills/twill-activity/references/terms.en.md';p.write_text('Read new terms');self.rejected()
 def test_root_policy_forwarder_forbidden(self):
  (self.r/'DELIVERY.en.md').write_text('[new](language/policies/DELIVERY.en.md)');self.rejected()
 def test_decision_mirror_forbidden(self):
  p=self.r/'decision/decision-classes.json';p.parent.mkdir(exist_ok=True);shutil.copy2(self.r/'language/decisions/decision-classes.json',p);self.rejected()
 def test_old_skill_edition_forbidden(self):
  p=self.r/'discoverable-goals/twill-code-development/SKILL.md';p.write_text(p.read_text().replace('twill-language: "2.0.0"','twill-language: "1.1.0"'));self.rejected()
 def test_old_protocol_requirement_forbidden(self):
  p=self.r/'internal/skills/twill-refactoring/SKILL.md';p.write_text(p.read_text().replace('bundled twill-activity 2.0.0','bundled twill-activity 1.2.0'));self.rejected()
 def test_missing_binding_forbidden(self):
  (self.r/'internal/skills/twill-refactoring/language-binding.json').unlink();self.rejected()
 def test_language_digest_changed(self):
  p=self.r/'language/TERMS.en.md';p.write_text(p.read_text()+'\nChanged definition.\n');self.rejected()
 def test_duplicate_term_forbidden(self):
  p=self.r/'language/TERMS.en.md';t=p.read_text();p.write_text(t+'\n'+next(l for l in t.splitlines()if l.startswith('| G01 ')));self.rejected()
 def test_old_field_alias_rejected(self):
  p=self.r/'discoverable-goals/twill-design-solution/bindings/design.json';d=la.load(p);d['cal_invariants_overrides']=d.pop('twill_invariants_overrides');p.write_text(json.dumps(d));self.rejected()
 def test_missing_canonical_policy(self):
  (self.r/'language/policies/DELIVERY.en.md').unlink();self.rejected()
 def test_alternative_authority(self):
  p=self.r/'internal/skills/twill-as-is/language-binding.json';d=la.load(p);d['manifest_ref']='subject.json';p.write_text(json.dumps(d));self.rejected()
 def test_stale_review_evidence_detected(self):
  p=self.r/'internal/skills/twill-to-be/references/contract.en.md';p.write_text(p.read_text()+'\nClaim changed.\n');self.rejected()
 def test_compat_flag_must_be_false(self):
  p=self.r/'language/LANGUAGE-MANIFEST.json';d=la.load(p);d['backward_compatibility']=True;p.write_text(json.dumps(d));self.rejected()
if __name__=='__main__':unittest.main()
