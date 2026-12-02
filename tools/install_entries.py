"""Explicit installer of public read-through skill entries. Default is dry-run; never overwrite different content."""
from pathlib import Path
import argparse,json,os
from urllib.parse import quote
from package_check import discover
from language_audit import scan as audit_language

def install(root:Path,destination:Path,apply:bool=False)->list[dict]:
    root=root.resolve();destination=destination.resolve();plan=[]
    audit=audit_language(root)
    if not audit["passed"]:raise ValueError("Current Twill language invalid: "+"; ".join(audit["errors"]))
    for g in discover(root):
        path=destination/g['name']/'SKILL.md';source=root/g['path']
        ref=quote(os.path.relpath(source,path.parent).replace(os.sep,'/'),safe='/.-_')
        text='---\nname: '+g['name']+'\ndescription: '+json.dumps(g['description'])+'\ndisable-model-invocation: false\n---\n\nRead [the complete goal instructions]('+ref+') before acting. Follow their factual verification policy, bindings and Twill dependencies through explicit file reads. This is a public entry, not a new workflow or an authority grant.\n'
        if path.exists()and path.read_text()!=text:raise FileExistsError('Refuse to overwrite different entry: '+str(path))
        plan.append({'name':g['name'],'entry':str(path),'source':str(source),'relative_reference':ref,'already_matching':path.exists()})
    if apply:
        for x in plan:
            p=Path(x['entry']);source=Path(x['source']);g=next(g for g in discover(root)if g['name']==x['name'])
            p.parent.mkdir(parents=True,exist_ok=True)
            text='---\nname: '+g['name']+'\ndescription: '+json.dumps(g['description'])+'\ndisable-model-invocation: false\n---\n\nRead [the complete goal instructions]('+x['relative_reference']+') before acting. Follow their factual verification policy, bindings and Twill dependencies through explicit file reads. This is a public entry, not a new workflow or an authority grant.\n'
            p.write_text(text)
    return plan
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);a.add_argument('--skills-dir',type=Path,required=True);a.add_argument('--apply',action='store_true');n=a.parse_args()
    try:print(json.dumps({'applied':n.apply,'entries':install(n.root,n.skills_dir,n.apply)},ensure_ascii=False,indent=2))
    except (ValueError,FileExistsError)as e:a.exit(2,str(e)+'\n')
