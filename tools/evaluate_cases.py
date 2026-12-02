"""Evaluate predefined decision fixtures; expected answers kept outside agent-input files."""
from pathlib import Path
import argparse,json
from package_check import read,selected_steps
from policy_checks import policy

def evaluate(root:Path,case:dict):
    f=case['facts'];kind=case['kind']
    if kind=='goal_completion':
        d=read(root/f"discoverable-goals/{case['goal_skill']}/workflow.json")
        if d['name']=='twill-code-development' and any(type(f.get('options',{}).get(k)) is not bool for k in ('publish','adopt')):return 'not_supported'
        required=list(d['completion_predicates'])
        for option,checks in d.get('conditional_completion_predicates',{}).items():
            if f.get('options',{}).get(option):required+=checks
        return 'supported' if all(f.get(k)is True for k in required)else 'not_supported'
    if kind=='code_route':
        try:
            d=read(root/'discoverable-goals/twill-code-development/workflow.json')
            return ','.join(s['id']for s in selected_steps(d,f))
        except ValueError:return 'clarify_task_options'
    return policy(kind,f)

def run(root:Path)->dict:
    cases=read(root/'evaluation/inputs/cases.json');expected=read(root/'evaluation/expected/answers.json');rows=[]
    for c in cases:
        try:observed=evaluate(root,c)
        except Exception as e:observed='ERROR:'+str(e)
        rows.append({'id':c['id'],'observed':observed,'expected':expected[c['id']],'passed':observed==expected[c['id']]})
    return {'kind':'deterministic fixtures over declared facts; not agent execution or proof of those facts','total':len(rows),'passed':sum(r['passed']for r in rows),'results':rows}
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);a.add_argument('--output',type=Path);o=a.parse_args();r=run(o.root);s=json.dumps(r,ensure_ascii=False,indent=2)
    if o.output:o.output.parent.mkdir(parents=True,exist_ok=True);o.output.write_text(s+'\n')
    print(s);raise SystemExit(r['total']!=r['passed'])
