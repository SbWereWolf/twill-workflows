"""Tests of recorded concrete delivery proofs, including falsified copies."""
from pathlib import Path
import json,sys,unittest,tempfile,shutil
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from verify_scenario_deliveries import verify
CASES=ROOT/'evaluation/executed/cases'
class ScenarioDeliveryTests(unittest.TestCase):
 def test_all_sixteen_concrete_deliveries(self):
  r=verify(CASES);self.assertTrue(r['passed'],r);self.assertEqual(r['case_count'],16);self.assertEqual(r['item_count'],27)
 def test_original_invites_and_internal_instructions_preserved(self):
  r=json.loads((ROOT/'verification/source-preservation.json').read_text())
  self.assertEqual(len(r['unchanged_scenario_invites']),16);self.assertEqual(len(r['unchanged_internal_skill_entrypoints']),23)
  self.assertTrue(all(x['identical']for v in ('unchanged_scenario_invites','unchanged_internal_skill_entrypoints')for x in r[v]))
 def mutated(self,change):
  with tempfile.TemporaryDirectory()as td:
   p=Path(td)/'cases';shutil.copytree(CASES,p);change(p);r=verify(p);self.assertFalse(r['passed']);self.assertTrue(r['errors'])
 def test_missing_destination_not_delivered(self):
  self.mutated(lambda p:(p/'documentation/customer-target/RESULT.ru.md').unlink())
 def test_tampered_destination_rejected(self):
  self.mutated(lambda p:(p/'documentation/customer-target/RESULT.ru.md').write_text('different'))
 def test_unsent_notification_not_delivery(self):
  def m(p):
   q=p/'task/delivery.json';d=json.loads(q.read_text());d['notification']['sent']=False;q.write_text(json.dumps(d))
  self.mutated(m)
 def test_wrong_notification_revision_rejected(self):
  def m(p):
   q=p/'verify/customer-inbox/H-001.json';d=json.loads(q.read_text());d['result']=[];q.write_text(json.dumps(d))
  self.mutated(m)
 def test_service_effect_mismatch_rejected(self):
  def m(p):
   d=json.loads((p/'restore/delivery.json').read_text());ref=next(x for x in d['items']if x['kind']=='service')['observation_refs'][0]
   q=p/'restore'/ref;e=json.loads(q.read_text());e['stdout']='degraded\n';q.write_text(json.dumps(e))
  self.mutated(m)
 def test_no_claim_of_independent_ai(self):
  rows=json.loads((CASES/'summary.json').read_text())['cases']
  self.assertTrue(all('not independent AI evaluation'in x['mode']for x in rows))
if __name__=='__main__':unittest.main()
