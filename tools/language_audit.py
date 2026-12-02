#!/usr/bin/env python3
"""Current-edition validation. No legacy path/schema lookup or fallback.

Checks declarations, exact source identities and curated semantic guardrails;
not a proof of arbitrary natural-language correctness or actor authenticity.
"""
from __future__ import annotations
import argparse, hashlib, json, re
from pathlib import Path
from urllib.parse import unquote

EDITION = '2.0.0'
PACKAGE = '3.1.0'
FORMER = (
 'UNDERSTANDING.en.md','COMPOSITION.en.md','DELIVERY.en.md','DECISION-POLICY.en.md',
 'decision/decision-classes.json','decision/action-types.json','decision/coverage.json','decision/INDEX.en.md',
 'internal/skills/twill-activity/references/terms.en.md',
 'internal/skills/twill-activity/references/rules.en.md',
 'internal/skills/twill-activity/references/commands-events.en.md',
 'internal/skills/twill-activity/references/records.en.md',
 'internal/skills/twill-activity/references/work-binding.en.md',
 'internal/skills/twill-activity/SOURCE-PRECEDENCE.ru.md',
 'internal/skills/twill-activity/assets/templates',
 'internal/skills/twill-activity/scripts',
)
def load(p: Path): return json.loads(p.read_text(encoding='utf8'))
def sha(p: Path): return hashlib.sha256(p.read_bytes()).hexdigest()
def target(root: Path, base: Path, ref: str) -> Path:
 p=(base/ref).resolve()
 if not p.is_relative_to(root.resolve()) or not p.is_file():raise ValueError('Missing/escaping direct reference: '+ref)
 return p

def binding_errors(root: Path, p: Path) -> list[str]:
 errors=[]
 try:
  b=load(p)
  if b.get('language_version')!=EDITION: errors.append('Unsupported language edition: '+str(p.relative_to(root)))
  m=target(root,p.parent,b['manifest_ref'])
  if m != (root/'language/LANGUAGE-MANIFEST.json').resolve(): errors.append('Alternative language authority: '+str(p))
  if b.get('manifest_sha256')!=sha(m): errors.append('Language manifest digest mismatch: '+str(p))
  if load(m).get('language_version')!=EDITION: errors.append('Mixed language edition: '+str(p))
  for e in b['consumer_files']:
   q=target(root,p.parent,e['ref'])
   if e['sha256']!=sha(q):errors.append('Consumer meaning/content changed: '+str(q.relative_to(root)))
  if not b['consumer_files']:errors.append('Empty binding')
 except (OSError,ValueError,KeyError,TypeError) as e:errors.append('Binding error '+str(p)+': '+str(e))
 return errors

def record_language_errors(record: dict, root: Path) -> list[str]:
 """Validate language identity only, not semantic fulfillment or record authority."""
 errors=[]
 if record.get('language_version')!=EDITION:errors.append('Unsupported or absent language_version')
 if record.get('language_manifest_ref')!='language/LANGUAGE-MANIFEST.json':errors.append('Noncanonical language manifest reference')
 if any(k.startswith('cal_')for k in record):errors.append('Obsolete field spelling is not accepted')
 if record.get('language_reference_base')!='package_root, distinct from Task work_root':errors.append('Ambiguous reference base')
 if not (root/'language/LANGUAGE-MANIFEST.json').is_file():errors.append('Canonical source unavailable')
 return errors

def scan(root: Path) -> dict:
 root=root.resolve();errors=[];counts={}
 try:
  m=load(root/'language/LANGUAGE-MANIFEST.json')
  if m.get('language_version')!=EDITION or m.get('workflows_version')!=PACKAGE:errors.append('Wrong current package/language edition')
  if m.get('backward_compatibility')is not False:errors.append('Compatibility must be disabled')
  for f in FORMER:
   if (root/f).exists() or (root/f).is_symlink():errors.append('Forbidden former path present: '+f)
  files=m['files']
  actual={str(p.relative_to(root/'language'))for p in (root/'language').rglob('*')if p.is_file()and p.name!='LANGUAGE-MANIFEST.json'}
  if set(files)!=actual:errors.append('Canonical inventory mismatch')
  for name,digest in files.items():
   q=target(root,root/'language',name)
   if sha(q)!=digest:errors.append('Canonical content changed: '+name)
  counts['canonical_files']=len(files)
  terms=(root/'language/TERMS.en.md').read_text()
  rows=re.findall(r'^\| (G\d{2}) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| (.+) \|$',terms,re.M)
  if {x[0]for x in rows}!={f'G{i:02}'for i in range(1,56)} or len(rows)!=55:errors.append('Term identity set incorrect')
  if len({x[1]for x in rows})!=55:errors.append('Duplicate term name')
  counts['terms']=len(rows)
  inv=(root/'language/INVARIANTS.en.md').read_text()
  ir=re.findall(r'^\| (R\d{2}) \| (.+) \|$',inv,re.M)
  if {x[0]for x in ir}!={f'R{i:02}'for i in range(1,30)}:errors.append('Invariant identity set incorrect')
  expected=load(root/'verification/language-source-anchors.json')
  for key,meaning in ir:
   if hashlib.sha256(meaning.encode()).hexdigest()!=expected['invariant_row_sha256'][key]:errors.append('Original invariant meaning changed: '+key)
  counts['invariants']=len(ir)
  cs=re.findall(r'^\| (C\d{2}) \|', (root/'language/COMMANDS-EVENTS.en.md').read_text(),re.M)
  es=re.findall(r'^\| (E\d{2}) \|', (root/'language/EVENTS.en.md').read_text(),re.M)
  if len(cs)!=26 or len(set(cs))!=26:errors.append('Command definitions incorrect')
  if len(es)!=27 or len(set(es))!=27:errors.append('Event definitions incorrect')
  counts.update(commands=len(cs),events=len(es))
  # Canonical definitions/policies have no normative back-edge into operation skills.
  for p in (root/'language').rglob('*.md'):
   for u in re.findall(r'\[[^\]]*\]\(([^\s)]+)\)',p.read_text()):
    if re.match(r'^[\w+.-]+:',u) or u.startswith('#'):continue
    q=(p.parent/unquote(u.split('#')[0])).resolve()
    if not q.exists():errors.append('Broken canonical reference: '+str(p.relative_to(root))+': '+u)
    if q.is_relative_to(root/'internal/skills') or q.is_relative_to(root/'discoverable-goals'):errors.append('Canonical language back-edge: '+u)
  skills=sorted((root/'discoverable-goals').glob('*/SKILL.md'))+sorted((root/'internal/skills').glob('*/SKILL.md'))
  if len(skills)!=45:errors.append('Expected 45 direct consumers')
  counts['skills']=len(skills)
  for p in skills:
   t=p.read_text();fm=t.split('---',2)[1]
   for key in ['twill-language','twill-language-manifest','twill-language-binding']:
    if len(re.findall(r'^  '+key+':',fm,re.M))!=1:errors.append('Absent/duplicate language pin: '+str(p.relative_to(root))+': '+key)
   if '  twill-language: "2.0.0"'not in fm:errors.append('Wrong skill language edition: '+str(p))
   if re.search(r'twill-activity\s+1\.[012]\.0',fm):errors.append('Obsolete required protocol edition: '+str(p))
   mp=re.search(r'^  twill-language-manifest: "([^"]+)"',fm,re.M)
   if not mp or target(root,p.parent,mp[1])!=(root/'language/LANGUAGE-MANIFEST.json').resolve():errors.append('Indirect manifest reference: '+str(p))
   errors+=binding_errors(root,p.parent/'language-binding.json')
  # Explicit current field; absence does not silently accept the old spelling.
  for p in (root/'discoverable-goals').glob('*/bindings/*.json'):
   d=load(p)
   if d.get('twill_invariants_overrides')!=[] or 'cal_invariants_overrides'in d:errors.append('Missing current invariant declaration or obsolete alias: '+str(p))
  for p in (root/'language/records').glob('*.json'):errors+=record_language_errors(load(p),root)
  audit=load(root/'verification/skill-language-review.json')
  current={p.parent.name for p in skills}
  if {x['skill']for x in audit['skills']}!=current or len(audit['skills'])!=45:errors.append('Semantic review does not cover actual skill set')
  for row in audit['skills']:
   if not row.get('distinction_checked') or not row.get('reason') or not row.get('evidence'):errors.append('Empty semantic assessment: '+row['skill'])
   for e in row['evidence']:
    q=target(root,root,e['path'])
    if sha(q)!=e['sha256']:errors.append('Review evidence is stale: '+e['path'])
  # Definite known contradictory wording, not a general natural-language theorem prover.
  forbidden=['When both are false, integration completes this workflow.',
    'Ask Customer only where an actual CustomerDecision is required',
    'internal metadata is not an access-control or hiding mechanism']
  for p in skills:
   text=p.read_text()
   for s in forbidden:
    if s in text:errors.append('Known contradiction: '+str(p)+': '+s)
  counts['reviewed_skills']=len(audit['skills'])
 except (OSError,ValueError,KeyError,TypeError)as e:errors.append(type(e).__name__+': '+str(e))
 return {'passed':not errors,'counts':counts,'errors':errors,'scope':'Current-edition structure, declared meanings, source anchors and curated semantic constraints. Not independent AI or a proof of arbitrary text.'}

def main():
 a=argparse.ArgumentParser();a.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);a.add_argument('--output',type=Path);n=a.parse_args();r=scan(n.root);s=json.dumps(r,ensure_ascii=False,indent=2)
 if n.output:n.output.parent.mkdir(parents=True,exist_ok=True);n.output.write_text(s+'\n')
 print(s);raise SystemExit(not r['passed'])
if __name__=='__main__':main()
