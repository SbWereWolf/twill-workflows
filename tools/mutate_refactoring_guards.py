"""Isolated mutation experiments: a killed mutant means a fixed test detected it."""
from pathlib import Path
import argparse,json,os,shutil,subprocess,sys,tempfile

MUTANTS=[
 ('skip_guard','tools/check_decision_cases.py','  if failure:return failure','  if False:return failure','test_refactoring.RefactoringEvidenceTests.test_no_assessment_is_not_skip'),
 ('accept_incomplete_dimensions','tools/refactoring_checks.py','    complete=not assessment_errors(ass)','    complete=True','test_refactoring.RefactoringEvidenceTests.test_nine_dimensions_required'),
 ('allow_actionable_skip','tools/refactoring_checks.py',"        if actionable:return 'denied_refactoring_actionable_skip'","        if False:return 'denied_refactoring_actionable_skip'",'test_refactoring.RefactoringEvidenceTests.test_actionable_candidate_blocks_skip'),
 ('ignore_behavior_failure','tools/refactoring_checks.py'," or f.get('preservation')!='confirmed' or not f.get('expectations_unchanged')"," or not f.get('expectations_unchanged')",'test_refactoring.RefactoringEvidenceTests.test_broken_behavior_is_not_improved'),
 ('pretend_restored','tools/refactoring_checks.py'," or not f.get('baseline_restored') or f.get('preservation')!='confirmed'"," or f.get('preservation')!='confirmed'",'test_refactoring.RefactoringEvidenceTests.test_no_fake_restoration')]

def execute(root):
 results=[]
 for id,rel,old,new,test in MUTANTS:
  with tempfile.TemporaryDirectory() as td:
   dst=Path(td)/'p';shutil.copytree(root,dst,ignore=shutil.ignore_patterns('__pycache__','executed','replayed-2.2.0'))
   p=dst/rel;txt=p.read_text()
   if old not in txt:raise ValueError('mutation target missing: '+id)
   p.write_text(txt.replace(old,new,1))
   env=os.environ.copy();env['PYTHONDONTWRITEBYTECODE']='1'
   run=subprocess.run([sys.executable,'-B','-S','-m','unittest',test,'-v'],cwd=dst/'verification',env=env,capture_output=True,text=True,timeout=20)
   killed=run.returncode!=0 and 'FAIL:' in run.stderr and 'AssertionError' in run.stderr and 'ERROR:' not in run.stderr
   results.append({'mutant':id,'test':test,'file':rel,'exit_code':run.returncode,'stdout':run.stdout,'stderr':run.stderr,'detected_by_assertion':killed})
 return {'kind':'True code mutations in disposable copies, no LLM run','total':len(results),'killed':sum(x['detected_by_assertion']for x in results),'results':results}

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--output',type=Path,required=True);a=p.parse_args();r=execute(a.root)
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'total':r['total'],'killed':r['killed']}));raise SystemExit(r['total']!=r['killed'])
