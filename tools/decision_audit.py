"""Pure decision completeness/traceability checks. No model invocation, no workflow runner.

--build writes a deterministic coverage map; the default invocation compares it to sources and validates
all closed decisions, actor contexts, action types, skill references and mandatory branches.
"""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path

def load(p):return json.loads(p.read_text(encoding='utf8'))
def hash_file(p):return hashlib.sha256(p.read_bytes()).hexdigest()

SUBJECT_CLASSES={
 'twill-to-be':['DC01','DC02','DC34'],
 'twill-as-is':['DC01','DC02','DC08'],
 'twill-solution-planning':['DC04','DC07','DC09'],
 'twill-red-tests':['DC06','DC28'],
 'twill-green-implementation':['DC07','DC08','DC09','DC10','DC11'],
 'twill-refactoring':['DC08','DC29'],
 'twill-documentation':['DC08','DC36'],
 'twill-integration':['DC20','DC22','DC30'],
 'twill-publication':['DC20','DC22','DC30'],
 'twill-adoption':['DC20','DC22','DC24'],
 'twill-codebase-familiarization':['DC01','DC02','DC05'],
 'twill-evidence-analysis':['DC01','DC25'],
 'twill-external-assessment':['DC12','DC25'],
 'twill-failure-diagnostics':['DC01','DC26'],
 'twill-task-contract-authoring':['DC01','DC34'],
 'twill-sprint-composition':['DC34','DC35'],
 'twill-test-package-development':['DC06','DC28'],
 'twill-profiling':['DC06','DC27'],
 'twill-environment-change':['DC08','DC20','DC22'],
 'twill-service-restoration':['DC20','DC31'],
 'twill-data-migration':['DC20','DC32'],
 'twill-software-retirement':['DC20','DC33'],
}

def predicate_classes(pred):
 if pred=='understanding_verified':return ['DC01','DC02']
 if pred=='all_activity_acceptances' or pred.endswith('_acceptances'):return ['DC17']
 if pred.startswith('delivery_target'):return ['DC21','DC24']
 if pred.startswith('delivery_result'):return ['DC22','DC24']
 if pred.startswith('delivery_notification'):return ['DC23','DC24']
 if pred.startswith('delivery_evidence'):return ['DC10','DC24']
 if 'effect' in pred or 'behavior_preserv' in pred:return ['DC07','DC08','DC24']
 if 'identity' in pred or 'version' in pred:return ['DC10','DC24']
 if 'goal' in pred:return ['DC24']
 return ['DC06','DC24']

def make_coverage(r):
 subjects={};goals={}
 for p in sorted((r/'internal/skills').glob('*/subject.json')):
  sub=load(p);name=p.parent.name
  steps=[s['id']if isinstance(s,dict)else s for s in sub['work_steps']]
  qs=[q['id']if isinstance(q,dict)else q for q in sub['questions']]
  classes=SUBJECT_CLASSES[name]
  subjects[name]={
   'skill':str((p.parent/'SKILL.md').relative_to(r)),
   'contract':str((p.parent/'references/contract.en.md').relative_to(r)),
   'descriptor':str(p.relative_to(r)),
   'activity_contract_gates':{gate:['DC03','DC17']for gate in ['Preparation.DoR','Preparation.DoD','Execution.DoR','Execution.DoD']},
   'material_worksteps':{step:['DC05']+classes for step in steps},
   'material_questions':{q:['DC01','DC05']+classes for q in qs},
   'subject_conclusion_classes':classes,
   'note':'Every step/question assessment is handled under the assigned current Twill Operation; no automatic extra inspection or role. A question not applicable requires original authorization and an attributable decision.'}
 for p in sorted((r/'discoverable-goals').glob('*/workflow.json')):
  d=load(p);name=p.parent.name
  goals[name]={
   'skill':str((p.parent/'SKILL.md').relative_to(r)),
   'goal_binding':str((p.parent/'binding.en.md').relative_to(r)),
   'workflow':str(p.relative_to(r)),
   'selection':['DC01','DC02','DC37'],
   'subject_method_steps':[{ 'id':s['id'],'subject':s['subject'],'class_ids':['DC03','DC05','DC17','DC37']+SUBJECT_CLASSES[s['subject']]} for s in d['steps']],
   'completion_predicates':{pred:predicate_classes(pred)for pred in d['completion_predicates']},
   'terminal_decision':'DC24',
   'delivery':['DC20','DC21','DC22','DC23','DC24'],
   'note':'Final decision requires actual Reviewer authority and accepted Subject Activity results; predicates are not mere checked boxes.'}
 return {'schema':'twill-decision-coverage-1','version':'3.0.0','source':'Actual 3.0.0 skill documents, subject descriptors and Goal workflows, not previous discussion',
 'universal_skill':'internal/skills/twill-activity/SKILL.md',
 'universal_operation_classes':{
  'Preparation.Work':['DC01','DC02','DC03','DC04','DC05','DC10','DC11'],
  'Execution.Work':['DC03','DC05','DC06','DC07','DC08','DC09','DC10','DC11','DC16','DC20'],
  'Primary.Inspection':['DC06','DC07','DC08','DC09','DC10','DC12','DC13','DC16','DC18'],
  'Remediation.Work':['DC05','DC07','DC08','DC10','DC11','DC14','DC15'],
  'CorrectionReview':['DC07','DC08','DC10','DC14','DC15'],
  'DoD.Validation':['DC10','DC17'],
  'Customer.Decision':['DC19'],
  'Task.Delivery':['DC20','DC21','DC22','DC23','DC24']},
 'subject_skills':subjects,'goal_skills':goals}

def check(r):
 issues=[];decision=load(r/'language/decisions/decision-classes.json');types=load(r/'language/decisions/action-types.json')['actions'];by_id={x['id']:x for x in decision['classes']}
 if len(by_id)!=len(decision['classes']):issues.append('duplicate decision class IDs')
 if len(set(types))!=len(types):issues.append('duplicate action IDs')
 used=set()
 for dc in decision['classes']:
  if not dc['contexts']or not dc['selection_rule']or not dc['source_rule']or not dc['assessment_basis']:issues.append('missing decision method '+dc['id'])
  codes=set()
  for o in dc['outcomes']:
   if o['id']in codes:issues.append('duplicate outcome '+dc['id']+'.'+o['id'])
   codes.add(o['id']);actions=o['actions']
   if set(actions)!=set(dc['contexts']):issues.append('missing/extra role branch '+dc['id']+'.'+o['id'])
   if not o.get('required_record') or not o.get('effect'):issues.append('no analysis/decision record '+dc['id']+'.'+o['id'])
   for ctx,act in actions.items():
    used.add(act)
    if act not in types:issues.append('undeclared action '+act);continue
    if ctx not in types[act]['contexts']:issues.append('wrong action context '+dc['id']+'/'+ctx+'/'+act)
    if decision['context_actors'].get(ctx)not in types[act]['authorized_roles']:issues.append('wrong role '+dc['id']+'/'+ctx)
  if not codes:issues.append('empty decision class '+dc['id'])
 if used!=set(types):issues.append('unused or missing action type '+repr(sorted(set(types)-used)))
 # Independently anchored legal outcomes to catch dropped or renamed categories.
 expected=load(r/'evaluation/decision/expected-outcomes.json')
 if set(expected)!=set(by_id):issues.append('decision class set changed without independent expected coverage')
 for id,allowed in expected.items():
  if id in by_id and set(allowed)!={x['id']for x in by_id[id]['outcomes']}:issues.append('missing/renamed outcome '+id)
 coverage=make_coverage(r)
 src=r/'catalogue/decision-coverage.json'
 if not src.is_file()or load(src)!=coverage:issues.append('coverage map stale/unresolved: regenerate with --build')
 for item in [coverage['universal_skill']]+[x[k] for x in coverage['subject_skills'].values() for k in ['skill','contract','descriptor']]+[x[k]for x in coverage['goal_skills'].values()for k in ['skill','goal_binding','workflow']]:
  if not (r/item).is_file():issues.append('missing cited skill source '+item)
 used_classes=set(coverage['universal_operation_classes'].get('Customer.Decision',[]))
 for sub,rec in coverage['subject_skills'].items():
  for k in ['material_worksteps','material_questions','activity_contract_gates']:
   for vals in rec[k].values():used_classes.update(vals)
 for rec in coverage['goal_skills'].values():
  for vals in rec['completion_predicates'].values():used_classes.update(vals)
  used_classes.update(rec['selection']);used_classes.update(rec['delivery'])
  for s in rec['subject_method_steps']:used_classes.update(s['class_ids'])
 for vals in coverage['universal_operation_classes'].values():used_classes.update(vals)
 if not used_classes<=set(by_id):issues.append('coverage references absent class')
 if used_classes!=set(by_id):issues.append('unmapped decision class '+repr(sorted(set(by_id)-used_classes)))
 if len(coverage['subject_skills'])!=22:issues.append('subject count changed')
 if len(coverage['goal_skills'])!=21:issues.append('goal count changed')
 # Ensure actual skill loading path connects to normative rule; don't silently bypass action tables.
 policy='language/policies/DECISION-POLICY.en.md'
 for p in (r/'discoverable-goals').glob('*/SKILL.md'):
  if policy not in p.read_text():issues.append('public goal lacks decision policy '+p.parent.name)
 for p in (r/'internal/skills').glob('*/SKILL.md'):
  if p.parent.name!='twill-activity' and ('subject binding' not in p.read_text().lower() and 'subject-binding.en.md' not in p.read_text()):issues.append('internal subject lacks common binding '+p.parent.name)
 if policy not in (r/'internal/skills/twill-activity/SKILL.md').read_text():issues.append('universal missing decision policy')
 if policy not in (r/'internal/references/subject-binding.en.md').read_text():issues.append('shared subject binding missing policy')
 for p in (r/'discoverable-goals').glob('*/workflow.json'):
  d=load(p)
  if d.get('decision_policy_ref')!='../../language/policies/DECISION-POLICY.en.md':issues.append('goal workflow lacks policy '+p.parent.name)
  if d.get('processing_skill',{}).get('version')!='2.0.0':issues.append('stale twill-activity version '+p.parent.name)
 # Ensure no accidental new role or third phase in decision tables.
 if set(decision['context_actors'].values())-{'Customer','Executor','Reviewer'}:issues.append('new decision actor')
 if not {'DC07','DC08','DC17','DC24'}<=set(by_id):issues.append('mandatory side-effects/acceptance classes absent')
 return {'passed':not issues,'errors':issues,'counts':{'decision_classes':len(by_id),'outcomes':sum(len(x['outcomes'])for x in decision['classes']), 'action_types':len(types),'subject_skills':len(coverage['subject_skills']),'subject_worksteps':sum(len(x['material_worksteps'])for x in coverage['subject_skills'].values()),'subject_questions':sum(len(x['material_questions'])for x in coverage['subject_skills'].values()),'subject_gate_groups':sum(len(x['activity_contract_gates'])for x in coverage['subject_skills'].values()),'goal_skills':len(coverage['goal_skills']),'goal_completion_predicates':sum(len(x['completion_predicates'])for x in coverage['goal_skills'].values())}}

def main():
 a=argparse.ArgumentParser();a.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);a.add_argument('--build',action='store_true');a.add_argument('--output',type=Path);args=a.parse_args();r=args.root.resolve()
 if args.build:
  p=r/'catalogue/decision-coverage.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(make_coverage(r),indent=2,ensure_ascii=False)+'\n');print('Built',p);return
 res=check(r);out=json.dumps(res,ensure_ascii=False,indent=2)
 if args.output:args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(out+'\n')
 print(out);raise SystemExit(not res['passed'])
if __name__=='__main__':main()
