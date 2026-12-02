"""Compare old/new checks on identical declared records, not LLM success rates."""
from __future__ import annotations
import argparse,importlib.machinery,importlib.util,json,sys,tempfile
from pathlib import Path

def compare(root:Path):
    sys.path.insert(0,str(root/'tools'))
    from check_decision_cases import evaluate
    base=root/'evaluation/refactoring/baseline-2.2.0'
    loader=importlib.machinery.SourceFileLoader('original_cal_decision_checker',str(base/'tools/check_decision_cases.py.txt'))
    spec=importlib.util.spec_from_loader(loader.name,loader);old=importlib.util.module_from_spec(spec);loader.exec_module(old)
    cases=json.loads((root/'evaluation/refactoring/policy-comparison-cases.json').read_text())['cases']
    results=[]
    with tempfile.TemporaryDirectory() as td:
        oldroot=Path(td);(oldroot/'decision').mkdir()
        for name in ('decision-classes.json','action-types.json'):
            (oldroot/'decision'/name).write_bytes((base/'decision'/(name+'.txt')).read_bytes())
        for c in cases:
            before=old.evaluate(oldroot,c['record']);after=evaluate(root,c['record'])
            results.append({'id':c['id'],'old':before,'new':after,'expected_old':c['expected_old'],'expected_new':c['expected_new'],'passed':before==c['expected_old'] and after==c['expected_new']})
    return {'kind':'Offline comparison on identical DECLARED facts. Not skill execution by two AI agents, not measured model improvement.','total':len(results),'passed':sum(x['passed']for x in results),'results':results}

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);a.add_argument('--output',type=Path);ns=a.parse_args();r=compare(ns.root.resolve())
    if ns.output:ns.output.parent.mkdir(parents=True,exist_ok=True);ns.output.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(r['passed']!=r['total'])
