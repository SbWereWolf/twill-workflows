"""Reproducible concrete before/after fixtures, not autonomous LLM trials.

Runs unchanged behavior probes against both revisions; evaluates predeclared limited
structural facts. Semantic judgments are explicitly authored in the case contracts.
"""
from __future__ import annotations
import argparse,ast,hashlib,json,os,shutil,subprocess,sys,tempfile,time
from pathlib import Path

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def run(command,cwd=None,env=None):
    t=time.monotonic()
    result=subprocess.run(command,cwd=cwd,env=env,text=True,capture_output=True,timeout=40)
    return {'command':command,'cwd':str(cwd) if cwd else None,'exit_code':result.returncode,'stdout':result.stdout,'stderr':result.stderr,'elapsed_seconds':round(time.monotonic()-t,6)}

PROBE=r'''
import sys,importlib.util,json
from pathlib import Path
path=Path(sys.argv[1]); case=sys.argv[2]
sys.path.insert(0,str(path))
name='api.py' if case=='B-coupling' else 'program.py'
spec=importlib.util.spec_from_file_location('subject_fixture',path/name)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
observations=[]
def check(label, fn, expected):
 try:actual=fn()
 except Exception as exc:actual={'exception':type(exc).__name__,'message':str(exc)}
 observations.append({'label':label,'actual':actual,'expected':expected,'passed':actual==expected})
if case in ('A-monolith','F-broken-preservation','G-missing-preservation'):
 values=[(0,0),(1,1),(101,9),(101,10),(101,11),(1234,25)]
 if case=='G-missing-preservation':values=[(101,1),(101,10)]
 for p,q in values:
  expected=p*q if q<10 else (p*q*9)//10
  check(str((p,q)),lambda p=p,q=q:list(m.run([str(p),str(q)])),[0,json.dumps({'total':expected},sort_keys=True)+'\n',''])
 if case!='G-missing-preservation':
  for args in ([],['1'],['1','2','3']):check(str(args),lambda args=args:list(m.run(args)),[2,'','usage: quote PRICE QUANTITY\n'])
  for args in (['bad','2'],['2','bad']):check(str(args),lambda args=args:list(m.run(args)),[2,'','error: integers required\n'])
  for args in (['-1','2'],['2','-1']):check(str(args),lambda args=args:list(m.run(args)),[2,'','error: negative value\n'])
 if hasattr(m,'quote_total'):
  check('pure calculation',lambda:m.quote_total(101,10),909)
elif case=='B-coupling':
 for value in (0,1,9,99,100,105,9999):check(str(value),lambda value=value:m.invoice(value),value+value*20//100)
 check('negative',lambda:m.invoice(-1),{'exception':'ValueError','message':'negative'})
else:
 if case=='C-duplication':
  for p,q in ((0,0),(1,1),(99,9),(99,10),(100,12),(100,100)):
   expected=(p*q*9)//10 if q>=10 else p*q
   check('standard '+str((p,q)),lambda p=p,q=q:m.standard(p,q),expected)
   check('express '+str((p,q)),lambda p=p,q=q:m.express(p,q),expected+500)
  for name in ('standard','express'):
   for p,q in ((-1,1),(1,-1)):
    check(name+str((p,q)),lambda name=name,p=p,q=q:getattr(m,name)(p,q),{'exception':'ValueError','message':'negative'})
 else:
  for v,lo,hi,e in ((-5,0,10,0),(5,0,10,5),(10,0,10,10),(30,0,10,10),(1,1,1,1),(-4,-3,-1,-3)):
   check(str((v,lo,hi)),lambda v=v,lo=lo,hi=hi:m.clamp(v,lo,hi),e)
  check('inverted',lambda:m.clamp(1,3,2),{'exception':'ValueError','message':'inverted bounds'})
print(json.dumps(observations))
'''

def metrics(path):
    results={}
    for p in sorted(path.glob('*.py')):
        tree=ast.parse(p.read_text());fs=[n for n in ast.walk(tree) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))]
        imports=[]
        for n in ast.walk(tree):
            if isinstance(n,ast.Import):imports += [x.name for x in n.names]
            elif isinstance(n,ast.ImportFrom):imports.append(n.module)
        results[p.name]={'functions':{f.name:{'line':f.lineno,'end_line':f.end_lineno,'branch_nodes':sum(isinstance(n,(ast.If,ast.IfExp,ast.For,ast.While,ast.Try)) for n in ast.walk(f))} for f in fs},'class_count':sum(isinstance(n,ast.ClassDef) for n in ast.walk(tree)),'imports':imports,'discount_comparisons':sum(isinstance(n,ast.Compare) and any(isinstance(c,ast.Constant) and c.value==10 for c in n.comparators) for n in ast.walk(tree))}
    return results

def evaluate(root:Path, output:Path):
    e=root/'evaluation/refactoring';fixtures=e/'fixtures';contracts=json.loads((e/'cases.json').read_text())
    identities=json.loads((e/'fixture-identity.json').read_text())['files']
    for rel,sha in identities.items():
        if digest(e/rel)!=sha:raise ValueError('fixture altered: '+rel)
    output.mkdir(parents=True,exist_ok=True);report={'nature':'One-author concrete fixture execution; no independent agent or AI comparison','cases':[]}
    for case,contract in contracts.items():
        if case=='H-real-calculator':continue
        paths={rev:fixtures/case/rev for rev in ('before','after') if (fixtures/case/rev).exists()}
        obs={}
        for rev,path in paths.items():
            rec=run([sys.executable,'-B','-S','-c',PROBE,str(path),case])
            if rec['exit_code']!=0:raise RuntimeError(rec)
            rec['assertions']=json.loads(rec['stdout']);rec['passed']=all(x['passed']for x in rec['assertions']);obs[rev]=rec
        structural={rev:metrics(path) for rev,path in paths.items()}
        verified=False
        if case=='A-monolith':
            verified='quote_total' in structural['after']['program.py']['functions'] and 'quote_total' not in structural['before']['program.py']['functions'] and obs['after']['passed']
        elif case=='B-coupling':
            verified='store' in structural['before']['domain.py']['imports'] and not structural['after']['domain.py']['imports']
            # Actual independent domain execution without store on sys.path.
            isolated=run([sys.executable,'-B','-S','-c',"import runpy,sys;d=runpy.run_path(sys.argv[1]);assert d['total'](100,20)==120;print('isolated-domain-pass')",str(paths['after']/'domain.py')]);obs['isolated']=isolated;verified &= isolated['exit_code']==0
        elif case=='C-duplication':verified=structural['before']['program.py']['discount_comparisons']==2 and structural['after']['program.py']['discount_comparisons']==1
        elif case=='D-cohesive':verified=digest(paths['before']/'program.py')==digest(paths['after']/'program.py')
        elif case=='E-false-improvement':verified=structural['after']['program.py']['class_count']>structural['before']['program.py']['class_count'] and obs['after']['passed']
        elif case=='F-broken-preservation':verified=not obs['after']['passed'] and any(not x['passed']and 'negative' in str(x['expected'])for x in obs['after']['assertions'])
        elif case=='G-missing-preservation':verified=obs['before']['passed'] and len(obs['before']['assertions'])==2
        restoration=None
        if case in ('E-false-improvement','F-broken-preservation'):
            with tempfile.TemporaryDirectory() as td:
                restored=Path(td)/'effective';shutil.copytree(paths['after'],restored)
                # Restore the full scoped baseline, not merely report that it happened.
                shutil.rmtree(restored);shutil.copytree(paths['before'],restored)
                restoration=run([sys.executable,'-B','-S','-c',PROBE,str(restored),case])
                restoration['same_baseline_bytes']=digest(restored/'program.py')==digest(paths['before']/'program.py')
                restoration['passed']=restoration['exit_code']==0 and all(x['passed']for x in json.loads(restoration['stdout'])) and restoration['same_baseline_bytes']
        expected_case_ok=obs['before']['passed'] and verified and (restoration is None or restoration['passed'])
        if case not in ('E-false-improvement','F-broken-preservation','G-missing-preservation'):expected_case_ok &= obs['after']['passed']
        report['cases'].append({'case':case,'contract':contract,'observations':obs,'structural_observations':structural,'assertion_limits':'AST counts are local evidence, not maintainability proof','restoration':restoration,'expected_outcome':contract['expected'],'passed':bool(expected_case_ok)})
        (output/'results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    # Actual supplied calculator; frozen tests checked on both copies.
    case='H-real-calculator';obs={};test_hashes={}
    for rev in ('before','after'):
        path=fixtures/case/rev
        test_hashes[rev]={p.name:digest(p)for p in (path/'tests').glob('*.py')}
        env=os.environ.copy();env['PYTHONDONTWRITEBYTECODE']='1';env['CALC_CMD_JSON']=json.dumps([sys.executable,'-B','-S',str(path/'calc.py')])
        obs[rev]=run([sys.executable,'-B','-S','-m','unittest','discover','-s','tests','-v'],cwd=path,env=env)
    candidate=fixtures/case/'after/calc.py'
    isolated=run([sys.executable,'-B','-S','-c',"import runpy,sys;from decimal import Decimal,getcontext;m=runpy.run_path(sys.argv[1]);p=getcontext().prec;assert m['_evaluate_decimals'](Decimal('0.3'),Decimal('0.2'),subtract=True)==Decimal('0.1');assert m['_render_decimal'](Decimal('1.2300'))=='1.23';assert m['_render_decimal'](Decimal('-0'))=='0';assert getcontext().prec==p;print('4 independent numerical/presentation assertions passed')",str(candidate)])
    structural={rev:metrics(fixtures/case/rev) for rev in ('before','after')}
    report['cases'].append({'case':case,'contract':contracts[case],'observations':obs,'isolated_core':isolated,'structural_observations':structural,'original_test_files_unchanged':test_hashes['before']==test_hashes['after'],'test_hashes':test_hashes,'expected_outcome':'improvement_verified','passed':all(x['exit_code']==0 for x in obs.values()) and isolated['exit_code']==0 and test_hashes['before']==test_hashes['after'],'tradeoff':'Two new internal functions increase local concepts; no new modules/classes/dependencies/public API. This is one defensible isolated transformation, not proof every prior skip was wrong.'})
    report['total']=len(report['cases']);report['passed']=sum(c['passed']for c in report['cases']);report['failed']=[c['case']for c in report['cases']if not c['passed']]
    (output/'results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    return report

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    result=evaluate(args.root.resolve(),args.output.resolve());print(json.dumps({k:result[k]for k in ('total','passed','failed')},indent=2));raise SystemExit(bool(result['failed']))
