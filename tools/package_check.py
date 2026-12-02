"""Offline package verification. Checks declared contracts/bytes, not semantic truth or a live host."""
from __future__ import annotations
import argparse, hashlib, json, re
from pathlib import Path
from urllib.parse import unquote

def read(p: Path): return json.loads(p.read_text(encoding='utf-8'))
def digest(p: Path): return hashlib.sha256(p.read_bytes()).hexdigest()
def body_digest(p: Path): return hashlib.sha256(p.read_text(encoding='utf-8').split('---',2)[2].encode()).hexdigest()
def resolve(root: Path, base: Path, ref: str) -> Path:
    p=(base/ref).resolve()
    if not p.is_relative_to(root.resolve()): raise ValueError('Reference escapes package: '+ref)
    if not p.is_file(): raise ValueError('Missing dependency: '+str(p))
    return p

def frontmatter(p: Path)->dict:
    text=p.read_text(encoding='utf-8')
    if not text.startswith('---\n') or len(text.split('---',2))!=3: raise ValueError('Missing frontmatter: '+str(p))
    fm=text.split('---',2)[1];result={}
    for key in ['name','description','compatibility','disable-model-invocation']:
        ms=re.findall(r'^'+key+r':\s*(.+)$',fm,re.M)
        if len(ms)>1:raise ValueError('Duplicate frontmatter field '+key)
        if ms:
            value=ms[0].strip()
            if key=='disable-model-invocation':
                if value not in ('true','false'):raise ValueError('Use explicit YAML boolean: '+str(p))
                value=value=='true'
            elif value.startswith('"'):value=json.loads(value)
            result[key]=value
    return result

def discover(root: Path, scan_roots: list[str]|None=None)->list[dict]:
    root=root.resolve();config=read(root/'discovery.json');roots=scan_roots or config['scan_roots'];seen=[]
    for sub in roots:
        base=(root/sub).resolve()
        if not base.is_relative_to(root) or not base.is_dir():raise ValueError('Invalid discovery root')
        for p in sorted(base.rglob('SKILL.md')):
            if p.is_symlink() or not p.resolve().is_relative_to(root):raise ValueError('Invalid symlink/escape')
            fm=frontmatter(p)
            if 'disable-model-invocation' not in fm:raise ValueError('Visibility flag missing '+str(p))
            if fm['disable-model-invocation']:continue
            seen.append({'name':fm['name'],'description':fm['description'],'path':str(p.relative_to(root))})
    names=[x['name'] for x in seen]
    if len(names)!=len(set(names)):raise ValueError('Duplicate discoverable name')
    expected=set(config['public_goal_names'])
    if set(names)!=expected:raise ValueError('Automatic discovery differs from the public catalogue; leaked or missing skill')
    return seen

def selected_steps(workflow: dict, options: dict|None=None)->list[dict]:
    options=options or {}
    if workflow['name']=='twill-code-development':
        if any(type(options.get(k)) is not bool for k in ('publish','adopt')):raise ValueError('Explicit Task-creation publish/adopt booleans required')
    return [s for s in workflow['steps'] if 'when' not in s or options.get(s['when']) is True]

def route_inputs(workflow: dict, options: dict)->set[str]:
    out=set(workflow['initial_inputs'])
    for flag,keys in workflow.get('conditional_inputs',{}).items():
        enabled=(options.get('adopt') and not options.get('publish')) if flag=='adopt_without_publish' else options.get(flag)
        if enabled:out.update(keys)
    return out

def route_errors(workflow: dict, options: dict)->list[str]:
    available=route_inputs(workflow,options);ids=set();errors=[]
    for s in selected_steps(workflow,options):
        if s['id'] in ids:errors.append('duplicate node '+s['id'])
        ids.add(s['id'])
        missing=set(s['requires'])-available
        if missing:errors.append('missing/circular prerequisites '+s['id']+':'+str(sorted(missing)))
        if s.get('requires_any') and not any(set(group)<=available for group in s['requires_any']):errors.append('missing alternative input '+s['id'])
        if available & set(s['provides']):errors.append('duplicate result owner '+s['id'])
        available.update(s['provides'])
    return errors

def check_workflow(root:Path,p:Path)->list[str]:
    d=read(p);errors=[]
    opts=[{'publish':a,'adopt':b} for a in (False,True)for b in (False,True)] if d['name']=='twill-code-development' else [{}]
    for o in opts:errors+=route_errors(d,o)
    if not d['steps'] or not d['completion_predicates']:errors.append('empty route/completion')
    if 'understanding_verified' not in d['completion_predicates']:errors.append('understanding omitted '+d['name'])
    for key in ('binding_ref','understanding_policy_ref'):
        try:resolve(root,p.parent,d[key])
        except (ValueError,KeyError) as e:errors.append(str(e))
    delivery=d.get('delivery',{})
    needed={'delivery_target_resolved','delivery_result_verified_at_target','delivery_notification_sent','delivery_evidence_recorded'}
    if delivery.get('required') is not True or delivery.get('notification_required') is not True: errors.append('mandatory delivery omitted '+d['name'])
    if delivery.get('additional_activity_required') is not False: errors.append('artificial delivery activity '+d['name'])
    if delivery.get('acknowledgement_required_by_default') is not False: errors.append('invented mandatory acknowledgement '+d['name'])
    if not needed<=set(d['completion_predicates']): errors.append('delivery predicates incomplete '+d['name'])
    try:
        resolve(root,p.parent,d['delivery_policy_ref'])
        resolve(root,p.parent,delivery['record_template_ref'])
    except (ValueError,KeyError) as e: errors.append(str(e))
    proc=d['processing_skill']
    try:
        proc_path=resolve(root,p.parent,proc['ref'])
        if digest(proc_path)!=proc['sha256']:errors.append('stale processing skill '+d['name'])
    except ValueError as e:errors.append(str(e))
    for s in d['steps']:
        try:
            f=resolve(root,p.parent,s['subject_ref'])
            if digest(f)!=s['subject_sha256']:errors.append('stale subject '+s['id'])
            bp=resolve(root,p.parent,s['activity_template_ref']);b=read(bp)
            if b['twill_invariants_overrides']:errors.append('Twill invariant override')
            if set(b['required_input_bindings'])!=set(s['requires']):errors.append('input binding mismatch '+s['id'])
            if b.get('requires_any',[])!=s.get('requires_any',[]):errors.append('alternative binding mismatch '+s['id'])
            if set(b['four_gates'])!={'Preparation.DoR','Preparation.DoD','Execution.DoR','Execution.DoD'}:errors.append('missing gate '+s['id'])
            src=resolve(root,bp.parent,b['base_subject']['ref'])
            if digest(src)!=b['base_subject']['sha256']:errors.append('stale base descriptor '+s['id'])
            subj=read(src);step_count=len(subj['work_steps']);used=b['execution_scope']['steps']
            if used!='all' and used!='complete' and (not isinstance(used,list) or any(type(i)is not int or not 1<=i<=step_count for i in used)):errors.append('invalid selected WorkSteps '+s['id'])
        except (ValueError,KeyError,TypeError) as e:errors.append(str(e))
    return errors

def anchors(text:str)->set[str]:
    out=set(re.findall(r'<a\s+id=["\']([^"\']+)',text))
    for t in re.findall(r'^#{1,6}\s+(.+)$',text,re.M):out.add(re.sub(r'[^\w\- ]','',t.lower(),flags=re.U).replace(' ','-'))
    return out

def links(root:Path)->tuple[int,list[str]]:
    n=0;errors=[]
    for p in root.rglob('*.md'):
        if 'provenance/poise' in str(p) or 'provenance/history-2.0.0' in str(p) or p.name=='original-code-development.en.md':continue
        text=re.sub(r'```.*?```','',p.read_text(encoding='utf-8'),flags=re.S)
        for url in re.findall(r'\[[^\]]*\]\(([^\s)]+)(?:\s+"[^"]*")?\)',text):
            if re.match(r'^[a-zA-Z]+:',url):continue
            path,_,anchor=unquote(url).partition('#');n+=1;target=(p.parent/path).resolve() if path else p
            if not target.exists():errors.append(str(p.relative_to(root))+': missing '+url);continue
            if anchor and target.is_file()and target.suffix=='.md'and anchor not in anchors(target.read_text()):errors.append(str(p.relative_to(root))+': missing anchor '+url)
    return n,errors

def validate(root:Path)->dict:
    root=root.resolve();counts={};errors=[]
    try:counts['discoverable_goals']=len(discover(root))
    except (ValueError,KeyError)as e:errors.append(str(e))
    skills=list((root/'internal/skills').glob('*/SKILL.md'))+list((root/'discoverable-goals').glob('*/SKILL.md'))
    counts['all_skills']=len(skills);counts['internal_skills']=len(list((root/'internal/skills').glob('*/SKILL.md')))
    for p in skills:
        try:
            fm=frontmatter(p)
            if fm.get('name')!=p.parent.name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',fm.get('name','')) or len(fm['name'])>64:errors.append('invalid name '+str(p))
            if not 0<len(fm.get('description',''))<=1024:errors.append('invalid description '+str(p))
            if not 0<len(fm.get('compatibility',''))<=500:errors.append('invalid compatibility '+str(p))
            expected='internal/skills/' in str(p)
            if fm.get('disable-model-invocation') is not expected:errors.append('incorrect visibility '+str(p))
            if not expected and ('language/policies/UNDERSTANDING.en.md' not in p.read_text() or '**without writing new code**' not in p.read_text()):errors.append('missing latest factual policy '+str(p))
            if not expected and 'language/policies/DELIVERY.en.md' not in p.read_text():errors.append('missing universal delivery policy '+str(p))
        except (ValueError,KeyError)as e:errors.append(str(e))
    catalogue=read(root/'catalogue/goals.json');gs=catalogue['goals'];counts['goals']=len(gs)
    if len({g['id']for g in gs})!=len(gs):errors.append('duplicate Goal ID')
    for g in gs:
        for ref in ('skill_ref','workflow_ref'):
            try:resolve(root,root/'catalogue',g[ref])
            except ValueError as e:errors.append(str(e))
    public_workflows=catalogue.get('public_workflows',[])
    if not public_workflows:errors.append('Missing public workflow catalogue')
    counts['public_workflows']=len(public_workflows)
    public_names=[g['name']for g in gs]+[w['name']for w in public_workflows]
    if len(public_names)!=len(set(public_names)):errors.append('Duplicate public entry name')
    if set(public_names)!=set(read(root/'discovery.json')['public_goal_names']):errors.append('Public entry catalogue differs from discovery')
    for w in public_workflows:
        for ref in ('skill_ref','processing_skill_ref'):
            try:
                target=resolve(root,root/'catalogue',w[ref])
                if ref=='skill_ref' and frontmatter(target).get('name')!=w['name']:errors.append('Public workflow entry name differs from its skill')
                if ref=='processing_skill_ref' and target!=(root/'internal/skills/twill-activity/SKILL.md').resolve():errors.append('Public workflow must use canonical twill-activity')
            except (ValueError,KeyError)as e:errors.append(str(e))
    for p in (root/'discoverable-goals').glob('*/workflow.json'):errors+=check_workflow(root,p)
    preserved=read(root/'provenance/preserved-files.json');counts['original_files_checked']=len(preserved)
    for x in preserved:
        p=root/x['destination'];mode=x['verification_mode']
        # Under Twill the recorded CAL source hash is immutable provenance.
        # A different hash is expected for source text whose namespace/links were renamed.
        # The Twill digest pins the migrated file against subsequent unauthorized edits.
        if digest(p)!=x['twill_sha256']:
            errors.append('migrated source file modified '+x['destination'])
        if mode.startswith('body-identical') and body_digest(p)!=x['twill_body_sha256']:
            errors.append('migrated algorithm body changed '+x['destination'])
    new=set(read(root/'catalogue/new-subject-names.json'));counts['new_subjects']=len(new);step_n=0
    for p in (root/'internal/skills').glob('*/subject.json'):
        d=read(p)
        if set(d['gates'])!={'Preparation.DoR','Preparation.DoD','Execution.DoR','Execution.DoD'}:errors.append('subject gates '+str(p))
        for f in d['definition_files']:
            try:
                q=resolve(root,p.parent,f['uri'])
                if digest(q)!=f['sha256']:errors.append('subject content digest '+str(p)+' '+f['uri'])
            except ValueError as e:errors.append(str(e))
        if p.parent.name in new:
            ids=[]
            for s in d['work_steps']:
                step_n+=1;ids.append(s['id'])
                for key in ('entry','inputs','method','result','verification','completion','continuation'):
                    if not s.get(key):errors.append('missing subject method field '+s['id']+'/'+key)
            for q in d['questions']:
                ids.append(q['id'])
                for key in ('text','applicability','sources','record_as','unknown_action'):
                    if not q.get(key):errors.append('missing question field')
            if len(ids)!=len(set(ids)):errors.append('duplicate subject ID')
    counts['new_subject_worksteps']=step_n
    pm=read(root/'provenance/poise-stage-mapping.json');counts['mapped_poise_nodes']=len(pm);routes=set();known={g['name']for g in gs}
    for row in pm:
        p=root/'provenance/poise'/row['source_file'];routes.add(row['goal_type']);s=next(x for x in read(p)['stages']if x['id']==row['stage'])
        if digest(p)!=row['source_sha256']:errors.append('Poise source hash mismatch')
        for k in ('handler','role','transitions','required_sections','instruction'):
            if s.get(k,[] if k=='required_sections' else {})!=row[k]:errors.append('Poise source field mismatch '+row['stage']+'/'+k)
        if row['public_goal']not in known:errors.append('unmapped Poise goal')
        if row['classification']=='Twill operation':
            if not (root/row['twill_operation_ref']).is_file():errors.append('missing Twill operation reference')
        else:
            sd=read(root/'internal/skills'/row['twill_subject_skill']/'subject.json')
            valid_ids={x if isinstance(x,str) else x['id'] for x in sd['work_steps']}
            if not set(row['twill_work_step_ids'])<=valid_ids:errors.append('unmapped subject WorkStep')
            if not (root/row['goal_binding_ref']).is_file():errors.append('missing goal binding')
    counts['poise_goals']=len(routes)
    code=read(root/'discoverable-goals/twill-code-development/workflow.json')
    if [s['id']for s in selected_steps(code,{'publish':False,'adopt':False})]!=[f'A{i:02}'for i in range(1,9)]:errors.append('mandatory integration boundary lost')
    if [s['id']for s in selected_steps(code,{'publish':True,'adopt':True})]!=[f'A{i:02}'for i in range(1,11)]:errors.append('optional publication/adoption sequence lost')
    n,le=links(root);counts['local_links']=n;errors+=le
    return {'kind':'structural/source/declared-dependency checks; not AI or installed-host execution','counts':counts,'errors':errors,'passed':not errors}

def main():
    a=argparse.ArgumentParser();a.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);a.add_argument('--output',type=Path);ns=a.parse_args();result=validate(ns.root);txt=json.dumps(result,ensure_ascii=False,indent=2)
    if ns.output:ns.output.parent.mkdir(parents=True,exist_ok=True);ns.output.write_text(txt+'\n')
    print(txt);raise SystemExit(not result['passed'])
if __name__=='__main__':main()
