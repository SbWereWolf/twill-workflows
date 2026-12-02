"""Verify actual files/recorded command observations from sandbox deliveries.
Does not establish human acknowledgement or an independent AI decision.
"""
from pathlib import Path
import hashlib,json,argparse,subprocess

def verify(root:Path)->dict:
 errors=[];items=0;cases=sorted(p for p in root.iterdir()if p.is_dir()and (p/'result.json').exists())
 for c in cases:
  d=json.loads((c/'delivery.json').read_text());n=d['notification'];h=json.loads((c/'handoff.json').read_text())
  if not n.get('sent'):errors.append(c.name+': notification unsent')
  nr=c/n['message_or_entry_ref']
  if not nr.is_file():errors.append(c.name+': inbox entry absent');continue
  message=json.loads(nr.read_text())
  if message['task']!=d['task_id']or message['result']!=d['items']:errors.append(c.name+': notification not for delivered revision')
  if h['result_refs']!=d['items']:errors.append(c.name+': Handoff mismatch')
  for x in d['items']:
   items+=1
   if x['kind']in ('file','service_report','versioned_file'):
    p=(c/x.get('delivered_file_ref',x['target'])).resolve()
    if not p.is_relative_to(c.resolve())or not p.is_file()or hashlib.sha256(p.read_bytes()).hexdigest()!=x['sha256']:errors.append(c.name+': missing/stale/wrong target '+x['target'])
    if x['kind']=='versioned_file':
     b=c/x['repository_bundle_ref'];q=subprocess.run(['git','bundle','list-heads',str(b)],capture_output=True,text=True)
     if q.returncode!=0 or x['revision']+' refs/heads/main'not in q.stdout:errors.append(c.name+': target branch not proven by bundle')
   elif x['kind']=='service':
    refs=x.get('observation_refs',[])
    if not refs:errors.append(c.name+': no service effect observation')
    for ref in refs:
     e=json.loads((c/ref).read_text())
     if e['exit_code']!=0 or e['stdout']!=x['expected_observation'] or x['target']not in e['argv']:errors.append(c.name+': wrong service observation')
   else:errors.append(c.name+': unsupported actual item kind')
  if d['service']and not any(x['kind']=='service_report'for x in d['items']):errors.append(c.name+': service report missing')
 return {'mode':'destination file reads and recorded subprocess effects; sandbox notification, not human receipt','case_count':len(cases),'item_count':items,'errors':errors,'passed':not errors and len(cases)==16}
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('root',type=Path);a.add_argument('--output',type=Path);ns=a.parse_args();r=verify(ns.root);s=json.dumps(r,ensure_ascii=False,indent=2)
 if ns.output:ns.output.write_text(s+'\n')
 print(s);raise SystemExit(not r['passed'])
