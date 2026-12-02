"""Verify the bundled tool registry and optional real A06 evidence receipts.

Structural/provenance guard only. It cannot authenticate analyzer process execution,
provider server responses, operator signature, or independent Reviewer decisions.
"""
from __future__ import annotations
import argparse,hashlib,json,re
from pathlib import Path
from tool_evidence import errors as receipt_errors

REQUIRED={'sonarqube','codescene','import-linter','deptrac','dependency-cruiser','jscpd','ast-grep'}
ARCH={'python':'import-linter','php':'deptrac','javascript':'dependency-cruiser','typescript':'dependency-cruiser'}
CANON_LANG={'python','php','javascript','typescript'}
def sha(path:Path)->str:
 h=hashlib.sha256()
 with path.open('rb') as f:
  for x in iter(lambda:f.read(1048576),b''):h.update(x)
 return h.hexdigest()

def catalogue_errors(root:Path)->list[str]:
 e=[];p=root/'tooling/analyzers.json';c=json.loads(p.read_text())
 if c.get('schema')!='twill-analyzer-catalog-v1':e.append('wrong registry schema')
 if c.get('selection_authority')!='operator_harness_only':e.append('AI could choose tools')
 ts=c.get('tools',[])
 ids=[x.get('id') for x in ts if isinstance(x,dict)]
 if len(ids)!=len(ts) or len(ids)!=len(set(ids)) or not REQUIRED<=set(ids):e.append('missing or duplicate mandatory tool definitions')
 toolmap={x['id']:x for x in ts if isinstance(x,dict) and 'id' in x}
 for lang,tid in ARCH.items():
  if tid not in toolmap or lang not in toolmap[tid]['applicable_languages']:e.append('missing language specialist: '+lang)
 for tool in ts:
  if not tool.get('metrics') or not tool.get('configuration_required') or not tool.get('official_reference') or tool.get('can_issue_acceptance') is not False:
   e.append('incomplete/overauthoritative tool '+str(tool.get('id')))
  if not set(tool.get('applicable_languages',[]))<=CANON_LANG:e.append('wrong language '+str(tool.get('id')))
  m=[x.get('id') for x in tool['metrics']]
  if len(m)!=len(set(m)):e.append('duplicate metric '+tool['id'])
  for x in tool['metrics']:
   for k in ('unit','kind','aggregation','nominal_direction','meaning'):
    if not x.get(k):e.append('undefined '+tool['id']+'/'+x['id']+'/'+k)
  if tool.get('role') in ('','unknown',None):e.append('undefined tool role')
 profiles=json.loads((root/'tooling/profiles.example.json').read_text())
 if profiles.get('status')!='UNCONFIGURED_OPERATOR_EXAMPLE_NO_REAL_EXECUTION':e.append('example misleadingly configured')
 if set(profiles.get('profiles',{}))!=CANON_LANG:e.append('missing language profiles')
 for lang,data in profiles['profiles'].items():
  found=[x['id'] for x in data['analyzers']]
  if not {id for id in REQUIRED if lang in toolmap[id]['applicable_languages']}<=set(found):e.append('example omits applicable core tool '+lang)
  if data.get('specialist_architecture_tool')!=ARCH[lang]:e.append('example specialist changed '+lang)
  if len(found)!=len(set(found)) or any(x.get('required') is not True or x.get('config_sha256')!='OPERATOR_MUST_SET_64_HEX' for x in data['analyzers']):e.append('example improperly executable '+lang)
 ref=root/'internal/skills/twill-refactoring';skill=(ref/'SKILL.md').read_text()
 if 'version: "1.3.0"' not in skill or 'disable-model-invocation: true' not in skill:e.append('refactoring skill not pinned internal at 1.3.0')
 if not all(x in skill for x in ['tool-driven-evidence.en.md','../../../tooling/README.en.md','../../../tooling/INTERPRETATION.en.md']):e.append('skill missing operational references')
 subject=json.loads((ref/'subject.json').read_text())
 if subject.get('version')!='1.3.0' or 'A06-M4' not in subject['method_obligations']:e.append('A06 method not integrated')
 for f in subject['definition_files']:
  q=(ref/f['uri']).resolve()
  if not q.is_file() or sha(q)!=f['sha256']:e.append('subject pinned file wrong '+f['uri'])
 skills=list((root/'internal/skills').glob('*/SKILL.md'))+list((root/'discoverable-goals').glob('*/SKILL.md'))
 if len(skills)!=45 or len(list((root/'internal/skills').glob('*/SKILL.md')))!=23:e.append('full Twill skill catalogue missing')
 for p in skills:
  if p.name=='SKILL.md' and p.parent.name!='twill-refactoring':
   if 'twill-language' not in p.read_text():e.append('skill lost language binding '+p.parent.name)
 return e

def artifact_errors(root:Path,receipt:dict,outcome:str)->list[str]:
 e=receipt_errors(receipt,outcome)
 prof=receipt.get('operator_profile_ref')
 known={x['id'] for x in json.loads((Path(__file__).resolve().parents[1]/'tooling/analyzers.json').read_text())['tools']}
 if not set(receipt.get('required_tool_ids',[]))<=known:e.append('Unknown provider ID in receipt')
 if prof:
  p=(root/prof).resolve()
  if not p.is_relative_to(root.resolve()) or not p.is_file() or sha(p)!=receipt.get('operator_profile_sha256'):
   e.append('operator profile raw bytes not recoverable/matching')
  else:
   try:
    policy=json.loads(p.read_text())
    if policy.get('schema')!='twill-refactoring-operator-profile-v1':e.append('wrong operator profile schema')
    expected=policy.get('required_tools',[])
    ids=[x.get('id') for x in expected if isinstance(x,dict)]
    if len(ids)!=len(expected) or len(set(ids))!=len(ids) or set(ids)!=set(receipt.get('required_tool_ids',[])):
     e.append('Receipt selects a different tool set than operator profile')
    else:
     reported={x['id']:x for x in receipt.get('tools',[]) if isinstance(x,dict)}
     for selected in expected:
      item=reported.get(selected['id'],{})
      if selected.get('required') is not True or item.get('actual_version')!=selected.get('version') or item.get('configuration_sha256')!=selected.get('configuration_sha256'):
       e.append('Provider pin differs from operator profile: '+selected['id'])
    for key in ('baseline_state_id','candidate_state_id','boundary_ref'):
     if policy.get(key)!=receipt.get(key):e.append('Operator profile source boundary mismatch: '+key)
   except (OSError,ValueError,KeyError,TypeError) as exc:e.append('Unparseable operator profile: '+str(exc))
 for t in receipt.get('tools',[]):
  if not isinstance(t,dict):continue
  for side in ('baseline','candidate'):
   obs=t.get(side)
   if isinstance(obs,dict) and isinstance(obs.get('raw_report_ref'),dict):
    ref=obs['raw_report_ref'];name=ref.get('path')
    if name:
     p=(root/name).resolve()
     if not p.is_relative_to(root.resolve()) or not p.is_file() or sha(p)!=ref.get('sha256'):
      e.append(t.get('id','?')+': missing/damaged real '+side+' raw report')
 return e

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);ap.add_argument('--receipt',type=Path);ap.add_argument('--evidence-root',type=Path,help='Directory used to resolve operator profile and raw report paths');ap.add_argument('--outcome',default='improvement_verified');a=ap.parse_args()
 e=catalogue_errors(a.root)
 if a.receipt:
  r=json.loads(a.receipt.read_text());e+=artifact_errors((a.evidence_root or a.receipt.parent).resolve(),r,a.outcome)
 print(json.dumps({'passed':not e,'checks':['catalogue','profiles','45 skills','A06 refs','source pins']+(['raw receipt'] if a.receipt else []),'errors':e,'limitation':'Not proof of provider execution or semantic AI acceptance'},ensure_ascii=False,indent=2))
 raise SystemExit(bool(e))
if __name__=='__main__':main()
