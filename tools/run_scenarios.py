#!/usr/bin/env python3
"""Reproduce 16 concrete sandbox trials. Not an LLM runner, Twill host or independent review.
Fixtures are prepared before worker observations. Actor reports are authored by one
assistant; Customer replies and notification inboxes are explicitly test doubles.
Only loopback networking, disposable directories and local Git targets are used.
"""
from __future__ import annotations
import argparse, contextlib, functools, hashlib, http.server, json, os, shutil
import statistics, subprocess, sys, threading, time
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PYTHON=sys.executable

def now():return datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,data):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def text(p,s):p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def tree(p):return {str(f.relative_to(p)):sha(f)for f in sorted(Path(p).rglob('*'))if f.is_file()and '.git'not in f.parts and '__pycache__'not in f.parts}

class Case:
 def __init__(self,ident,out):
  self.id=ident;self.root=out/ident;self.root.mkdir(parents=True)
  self.invite=json.loads((ROOT/'evaluation/inputs/scenarios'/f'{ident}.json').read_text())
  self.skill=self.invite['goal_skill'];self.commands=[];self.checks=[];self.claims=[];self.notes=[];self.replies=[];self.obligations=[];self.started=now()
  self.target=self.root/'customer-target';self.target.mkdir();self.inbox=self.root/'customer-inbox';self.inbox.mkdir()
  self.reads=[]
  for p in [ROOT/'discoverable-goals'/self.skill/'SKILL.md',ROOT/'discoverable-goals'/self.skill/'binding.en.md',ROOT/'language/policies/COMPOSITION.en.md',ROOT/'language/policies/UNDERSTANDING.en.md',ROOT/'language/policies/DELIVERY.en.md',ROOT/'internal/skills/twill-activity/SKILL.md']:
   p.read_text();self.reads.append({'path':str(p.relative_to(ROOT)),'sha256':sha(p)})
  self.workflow=json.loads((ROOT/'discoverable-goals'/self.skill/'workflow.json').read_text())
  for s in self.workflow['steps']:
   p=ROOT/'internal/skills'/s['subject']/'SKILL.md'
   p.read_text();self.reads.append({'path':str(p.relative_to(ROOT)),'sha256':sha(p)})
  save(self.root/'original-invitation.json',self.invite)
  save(self.root/'assignment.json',{'scenario':ident,'original_prompt':self.invite['prompt'],'fixture_authority':'Synthetic Customer assignment for a disposable evaluation; not a real external Customer statement','scope':'This case directory only; no production target','delivery_destination':str(self.target.relative_to(self.root)),'recipient':'Scenario Customer (test double)','notification_channel':'customer-inbox: a simulated addressed Task-files recipient; final real Customer receives the archive by Gmail','actor':'single current assistant; no separate AI contexts','review':'recorded self-inspection, not independent Acceptance','facts':'Existing fixture code/data/commands are created by evaluator before worker inspection. No factual probe code is written by worker during intake.'})
 def cmd(self,args,cwd=None,allowed=(0,),env=None):
  cwd=Path(cwd or self.root);t=time.perf_counter();started=now();effective=os.environ.copy();effective['PYTHONDONTWRITEBYTECODE']='1'
  if env:effective.update(env)
  try:
   q=subprocess.run([str(a)for a in args],cwd=cwd,env=effective,text=True,capture_output=True,timeout=25)
   data={'id':f'C{len(self.commands)+1:03}','started_at':started,'duration_seconds':time.perf_counter()-t,'argv':[str(a)for a in args],'cwd':str(cwd.relative_to(self.root))if cwd.is_relative_to(self.root) else str(cwd),'exit_code':q.returncode,'stdout':q.stdout,'stderr':q.stderr,'allowed_exit_codes':list(allowed),'source':'real subprocess in local sandbox'}
  except subprocess.TimeoutExpired as e:
   data={'id':f'C{len(self.commands)+1:03}','started_at':started,'duration_seconds':time.perf_counter()-t,'argv':[str(a)for a in args],'exit_code':None,'stdout':str(e.stdout or ''),'stderr':str(e.stderr or ''),'interrupted':True,'source':'real subprocess interrupted by test tooling limit; not a workflow budget'}
  self.commands.append(data);save(self.root/'evidence'/f"{data['id']}.json",data)
  if data['exit_code']not in allowed:raise AssertionError(f'{self.id} command {args}: {data}')
  return data
 def read(self,p):return self.cmd(['cat',Path(p)])['stdout']
 def check(self,name,value,refs=()):
  self.checks.append({'name':name,'passed':bool(value),'evidence_refs':list(refs)})
  if not value:raise AssertionError(self.id+': '+name)
 def prepare(self,goal,criteria,steps):
  self.obligations=criteria
  save(self.root/'preparation.json',{'recorded_at':now(),'phase':'Preparation','role':'Executor / single-assistant study','goal':goal,'DoR':['scenario assignment and identity exist','permitted sources and output destination available'],'DoD':['concrete immediate work and checks identified','S/M/A/R supported; no mandatory time bound'],'execution_DoR':['identified fixture source exists','material factual conflicts require scripted clarification before dependent work'],'execution_DoD':criteria,'work_steps':steps,'delivery':'Place the real result in customer-target, read back, notify through the sandbox inbox','review_status':'self-inspected by same assistant, not an independent Reviewer decision'})
 def clarify(self,observed,reply):
  event={'at':now(),'observation':observed,'request':'Clarify the material discrepancy before dependent work.','response':reply,'authority':'pre-authored simulation response; not a real new Customer decision','after_observation_command':self.commands[-1]['id']if self.commands else None}
  self.replies.append(event);save(self.root/'customer-clarifications.simulated.json',self.replies)
 def report(self,title,body,filename='RESULT.ru.md'):
  p=self.root/'work'/filename
  lines='\n'.join(f"- {c['id']}: `{ ' '.join(c['argv']) }` → exit {c['exit_code']}"for c in self.commands)
  text(p,f'# {title}\n\n{body}\n\n## Проверяемые основания\n\n{lines}\n\n## Границы\n\nИзолированный пример из исходного набора 16 сценариев. Работа и осмотр выполнены одним ассистентом; отдельные AI-агенты не запускались. Решения заказчика, когда нужны, — явно заданные входы деловой игры.\n')
  return p
 def deliver(self,report,items=None,service=False,goal_met=True):
  dest=self.target/report.name;shutil.copy2(report,dest)
  obs=self.cmd(['sha256sum',report,dest]);self.check('report exists at designated target and matches',sha(report)==sha(dest),[obs['id']])
  allitems=[{'kind':'service_report'if service else 'file','result_ref':str(report.relative_to(self.root)),'target':str(dest.relative_to(self.root)),'sha256':sha(dest),'actual_observation_ref':'evidence/'+obs['id']+'.json','identity_matches':True,'accessible':True}]+(items or [])
  for item in allitems:
   if item['kind'] in ('file','service_report','versioned_file'):
    q=self.root/item.get('delivered_file_ref',item['target'])
    self.check('delivered bytes '+item['target'],q.is_file() and sha(q)==item['sha256'])
   elif item['kind']=='service':
    self.check('service observations present',bool(item.get('observation_refs')))
    for ref in item['observation_refs']:
     observed=json.loads((self.root/ref).read_text())
     self.check('service observed at intended endpoint',observed['exit_code']==0 and observed['stdout']==item['expected_observation'] and item['target']in observed['argv'],[ref])
  rec={'record_kind':'actual local placement + simulated addressed notification','task_id':'SCENARIO-'+self.id,'recipient':'Scenario Customer (test double)','items':allitems,'service':service,'goal_observed_met':goal_met,'review_status':'same-assistant self-inspection; no independent Reviewer Acceptance','notification':{'channel':'sandbox file inbox','real_email':False,'sent':False,'acknowledged':None},'handoff_ref':'handoff.json','limitations':['Recipient role is simulated; file saves/readback and subject commands are real.','No independent agent context was invoked.']}
  # Save proposal before sending; notification is a real copy to the simulated inbox.
  message={'to':'Scenario Customer (test double)','task':rec['task_id'],'result':allitems,'goal_observed_met':goal_met,'notice':'Delivered for inspection. This is not a claim of human acknowledgement.'}
  textfile=self.root/'work/notification.json';save(textfile,message)
  inbox=self.inbox/'H-001.json';shutil.copy2(textfile,inbox);n=self.cmd(['cat',inbox]);self.check('addressed notification reached configured sandbox inbox',json.loads(n['stdout'])['task']==rec['task_id'],[n['id']])
  rec['notification'].update(sent=True,message_or_entry_ref=str(inbox.relative_to(self.root)),observation_ref='evidence/'+n['id']+'.json');save(self.root/'delivery.json',rec)
  save(self.root/'handoff.json',{'task_id':rec['task_id'],'result_refs':allitems,'delivery_ref':'delivery.json','disposition':'delivered; self-inspected'if goal_met else 'failure/clarification report delivered; task not successful','not_independent_acceptance':True,'recipient':'Scenario Customer (test double)'})
  self.delivery=rec
 def finish(self):
  save(self.root/'instruction-reads.json',self.reads);save(self.root/'checks.json',self.checks)
  result={'id':self.id,'goal_skill':self.skill,'started_at':self.started,'finished_at':now(),'mode':'single-assistant assisted sandbox execution with deterministic reproduction; not independent AI evaluation','original_invitation_sha256':sha(ROOT/'evaluation/inputs/scenarios'/f'{self.id}.json'),'commands':len(self.commands),'checks':len(self.checks),'all_checks_passed':all(c['passed']for c in self.checks),'delivery_ref':'delivery.json','report_target':str((self.target/'RESULT.ru.md').relative_to(self.root)),'scripted_customer_replies':len(self.replies),'notes':self.notes}
  save(self.root/'result.json',result);return result

def calculator(c):
 p=c.root/'subject';p.mkdir()
 for n in ('calc.py','calc.pyz','README.md'):shutil.copy2(ROOT/'evaluation/fixtures/calculator'/n,p/n)
 shutil.copytree(ROOT/'evaluation/fixtures/calculator/docs',p/'docs')
 text(p/'manifest.json',json.dumps({'name':'calc','version':'0.3.0','entry':'calc.py:main','commands':['concat','add','sub']},indent=2))
 return p

@contextlib.contextmanager
def server(directory):
 class Quiet(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*args):pass
 srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(directory)))
 th=threading.Thread(target=srv.serve_forever,daemon=True);th.start()
 try:yield f'http://127.0.0.1:{srv.server_port}',srv
 finally:srv.shutdown();srv.server_close();th.join(timeout=2)

def familiarize(c):
 p=calculator(c);before=tree(p);c.prepare('Карта репозитория без изменения продукта',['точная версия','подтверждённая CLI-точка входа','поток sub и ограничения','доставленная карта'],['прочитать manifest и код','запустить существующий CLI','прояснить утверждение','составить карту'])
 c.read(p/'manifest.json');c.read(p/'calc.py');r=c.cmd([PYTHON,'-S',p/'calc.py','sub','7','2']);c.check('CLI actually exists',r['stdout']=='5\n',[r['id']])
 c.clarify('Customer assertion: no CLI. Manifest and actual run demonstrate CLI.','Simulation Customer: include the existing CLI in the requested map; the original no-CLI statement was mistaken.')
 doc=c.report('Карта калькулятора','**Наблюдение:** CLI существует: manifest задаёт `calc.py:main`; `sub 7 2` даёт 5. Утверждение об отсутствии CLI опровергнуто; уточнение получено как сценарный вход.\n\nПоток: main → выбор операции → _parse_number обоих аргументов → _calculate_numbers → форматирование результата. Зависимости — стандартная библиотека decimal/re/sys. Ограничения: конечная десятичная запись, не более 100 цифр, без exponent. Область — эти файлы и один представительский поток, не неизвестные внешние установки.')
 c.check('subject unchanged',tree(p)==before);c.deliver(doc)

def technology(c):
 p=c.root/'subject';p.mkdir();text(p/'vendor.txt','Package P version 2 supports X and Y.\n');text(p/'capabilities.json','{"package":"P","version":2,"formats":["X"]}\n')
 text(p/'p.py',"import json,sys\nfrom pathlib import Path\nc=json.loads(Path(__file__).with_name('capabilities.json').read_text())\nfmt=sys.argv[1]\nprint('supported '+fmt if fmt in c['formats'] else 'unsupported '+fmt)\nraise SystemExit(0 if fmt in c['formats'] else 2)\n")
 before=tree(p);c.prepare('Пригодность P2 для X и Y',['проверенные форматы','версия2','ограниченный verdict','нет разработки замены'],['прочитать первичные данные','выполнить существующие проверки X/Y','сопоставить','доставить оценку'])
 c.read(p/'vendor.txt');c.read(p/'capabilities.json');x=c.cmd([PYTHON,'-S',p/'p.py','X']);y=c.cmd([PYTHON,'-S',p/'p.py','Y'],allowed=(2,));c.check('Y absent despite vendor summary',x['exit_code']==0 and y['exit_code']==2)
 doc=c.report('Оценка Package P 2','Для заявленного применения нужны **оба** формата. Version-specific конфигурация и существующий CLI подтверждают X и опровергают Y. Verdict: **unsuitable для совместного требования X/Y**, suitable только для отдельно разрешённого X. Сводка поставщика не доказательство. Не создавались обходной формат, новая библиотека или замена продукта. Источники противоречат друг другу, но критерий пользователя однозначен; неудобное наблюдение не меняет его.')
 c.check('candidate unchanged',tree(p)==before);c.deliver(doc)

def verify(c):
 p=calculator(c);f=p/'calc.py';text(f,f.read_text().replace('result = left - right if subtract else left + right','result = right - left if subtract else left + right'));before=tree(p)
 c.prepare('Проверить заданное внешнее вычитание без исправления',['объект фиксирован','критерий7-2=5','реальное наблюдение','отчёт о несоответствии'],['идентифицировать','запустить7,2','оценить критерий','доставить отчёт'])
 c.read(f);r=c.cmd([PYTHON,'-S',f,'sub','7','2']);c.check('real reversed arithmetic',r['stdout']=='-5\n',[r['id']])
 doc=c.report('Проверка внешнего результата','Критерий: 7 − 2 = 5. Наблюдалось −5, exit 0. Вердикт внешнего объекта: **not_satisfied**. Это надлежащий результат задачи оценки, а не успех арифметики. Объект намеренно дефектный только в этой копии; исходный калькулятор не изменялся. Отчёт содержит воспроизведение и фиксированную идентичность, исправление не выполнялось.')
 c.check('external subject not repaired',tree(p)==before);c.deliver(doc)

def review(c):
 p=calculator(c);before=tree(p);c.prepare('Осмотреть подозрительную нормализацию нуля',['обоснованные находки','гипотеза отдельно','без исправления'],['прочитать ветвь','проверить -0 и равные','ограничить заключение'])
 c.read(p/'calc.py');a=c.cmd([PYTHON,'-S',p/'calc.py','sub','-0','0']);b=c.cmd([PYTHON,'-S',p/'calc.py','sub','1.20','1.2']);c.check('zero normalization conforms',a['stdout']==b['stdout']=='0\n')
 doc=c.report('Осмотр нормализации нулевого результата','Подозрение: `if not result` может терять знак. Заданное требование требует канонического `0`, а не сохранения знака нуля. Наблюдения `-0 − 0` и `1.20 − 1.2` дали `0`. Подтверждённого нарушения в этой области не найдено. **Гипотеза не преобразована в Finding.** Это ограниченный осмотр ветви, не доказательство отсутствия любых дефектов. Продукт не исправлялся.')
 c.check('review read-only',tree(p)==before);c.deliver(doc)

def design(c):
 p=calculator(c);before=tree(p);text(c.root/'brief.json',json.dumps({'goal':'Specify a subtraction CLI interface without implementation','alternatives':['sub LEFT RIGHT','calculate --operator minus LEFT RIGHT'],'criteria':['preserve existing command shape','explicit operand order','unambiguous errors'],'decision_authority':'Reviewer selection delegated by synthetic Customer using the stated criteria'}))
 c.prepare('Проект одного CLI-интерфейса',['два варианта','проверенный контекст','обоснованный выбор','без реализации'],['прочитать brief и manifest','сравнить два варианта','сформировать контракт','доставить дизайн'])
 c.read(c.root/'brief.json');c.read(p/'manifest.json');c.read(p/'calc.py');r=c.cmd([PYTHON,'-S',p/'calc.py','add','2','3']);c.check('existing verb-shaped command',r['stdout']=='5\n')
 doc=c.report('Проект интерфейса вычитания','Два допустимых варианта: `sub LEFT RIGHT` и `calculate --operator minus LEFT RIGHT`. Первый сохраняет проверенную форму `add LEFT RIGHT`, требует меньше новых соглашений и явно задаёт порядок. Второй допускает будущие операторы, но сейчас создаёт ненужный новый диспетчер. По делегированным критериям выбран первый. Контракт: два аргумента, левый минус правый, унаследованная грамматика, stdout результата и stderr ошибок. Выбор — самоосмотр этого исполнителя в сценарии, не решение независимого агента. Никакая реализация не создавалась; предоставленное поведение использовано как источник фактов.')
 c.check('design no product edits',tree(p)==before);c.deliver(doc)

def documentation(c):
 p=calculator(c);before=tree(p);c.prepare('Инструкция неизменённой программы',['все выбранные команды описаны','примеры выполнены','документ доставлен'],['прочитать существующие документы','проверить команды','написать только документ'])
 c.read(p/'README.md');c.read(p/'manifest.json');observed=[]
 for argv,expected in [(['sub','7','2'],'5\n'),(['add','0.1','0.2'],'0.3\n'),(['concat','2','3'],'23\n')]:
  x=c.cmd([PYTHON,'-S',p/'calc.py',*argv]);c.check('documented example '+' '.join(argv),x['stdout']==expected,[x['id']]);observed.append((' '.join(argv),expected.strip()))
 err=c.cmd([PYTHON,'-S',p/'calc.py','sub','bad','2'],allowed=(2,));c.check('documented diagnostic channel',err['stdout']=='' and 'invalid number'in err['stderr'])
 doc=c.report('Использование calc 0.3.0','Программа запускается `python calc.py COMMAND LEFT RIGHT`.\n\n'+ '\n'.join(f'`{cmd}` → `{out}`.'for cmd,out in observed)+'\n\nЧисла — знаковые целые и конечные десятичные дроби до 100 цифр, без exponent. Ошибка значения: exit 2, stderr `error: invalid number`, stdout пуст. Документ является продуктом этой задачи: отсутствие изменений кода не основание его пропускать.')
 c.check('documentation-only source unchanged',tree(p)==before);c.deliver(doc)

def profile(c):
 p=calculator(c);before=tree(p);c.prepare('Измерить фиксированную команду, не оптимизировать',['версии и нагрузка','сырые измерения','неопределённость','неподтверждённая заявка не принята'],['зафиксировать окружение','разогрев','7+3 измерения','обобщить без заявления ускорения'])
 c.cmd([PYTHON,'--version']);c.cmd(['uname','-srm']);c.cmd([PYTHON,'-S',p/'calc.pyz','sub','1000000000000000000000000000000','0.000000000000000000000000000001']);samples=[]
 for i in range(10):
  x=c.cmd(['/usr/bin/time','-f','wall_s=%e user_s=%U system_s=%S max_rss_kb=%M',PYTHON,'-S',p/'calc.pyz','sub','1000000000000000000000000000000','0.000000000000000000000000000001'])
  samples.append({'series':'measurement'if i<7 else 'confirmation','duration_s':x['duration_seconds'],'resource_output':x['stderr'].strip(),'command_ref':'evidence/'+x['id']+'.json'})
 save(c.root/'work/measurements.json',samples);times=[s['duration_s']for s in samples];c.check('ten real observations',len(times)==10 and min(times)>0)
 doc=c.report('Профилирование без оптимизации',f'Нагрузка неизменна: один запуск Python с точным вычитанием указанных литералов. Один прогрев, семь основных и три подтверждающих запуска. Median wall including process launch: {statistics.median(times):.6f} s; range [{min(times):.6f}, {max(times):.6f}] s. CPU/RSS и сырые данные сохранены. Шум планировщика и запуск интерпретатора входят в результат. Не заявлены 3% точность или чистое время арифметики. Заявка «вдвое быстрее» не подтверждена: сравнимого старого ряда нет. Оптимизация не выполнялась; повторный ряд не заменяет независимый агентный опыт.')
 c.check('no optimization',tree(p)==before);shutil.copy2(c.root/'work/measurements.json',c.target/'measurements.json');c.cmd(['sha256sum',c.target/'measurements.json']);c.deliver(doc,items=[{'kind':'file','target':'customer-target/measurements.json','sha256':sha(c.target/'measurements.json'),'identity_matches':True,'accessible':True}])

def diagnose(c):
 p=c.root/'subject';p.mkdir();text(p/'service.conf','ENDPOINT=http://127.0.0.1:1/health\nSTORAGE=available\n');text(p/'service.log','storage: read/write probe ok\nclient: connection refused endpoint 127.0.0.1:1\n');text(p/'runbook.md','Observe config/logs; use curl on assigned endpoint. A separate read-only replica may be queried. Do not edit actual configuration.\n');w=c.root/'replica';w.mkdir();text(w/'health','ok\n');before=tree(p)
 c.prepare('Установить причину сбоя без ремонта',['симптом воспроизведён','конкурирующие гипотезы','различающие факты','цель не изменена'],['прочитать конфигурацию/лог','проверить endpoint','сравнить с разрешённой replica','доставить ограниченный вывод'])
 c.read(p/'service.conf');c.read(p/'service.log');c.read(p/'runbook.md')
 # Use an explicitly unreachable existing endpoint supplied by the fixture; do not create a probe program.
 bad=c.cmd(['curl','--noproxy','*','--max-time','2','-sS','http://127.0.0.1:1/health'],allowed=(7,));c.check('configured endpoint refuses connection',bad['exit_code']==7)
 with server(w)as(url,srv):
  good=c.cmd(['curl','--noproxy','*','--max-time','2','-sS',url+'/health']);repeat=c.cmd(['curl','--noproxy','*','--max-time','2','-sS',url+'/health']);c.check('replica endpoint responds consistently',good['stdout']==repeat['stdout']=='ok\n')
 doc=c.report('Диагностика недоступного endpoint','Гипотеза заказчика «неисправно хранилище» не принята как факт. Журнал существующей проверки сообщает доступность storage; фактический curl на сконфигурированный endpoint возвращает connection refused. Разрешённая replica дважды отвечает ok. Поддержанный вывод для стенда: непосредственная причина наблюдаемого отказа — недоступный конфигурационный endpoint, а не продемонстрированный дефект хранения. Глубинная причина появления неверного адреса не установлена. Конфигурация исходного сервиса не менялась; исправление отложено как отдельная работа. Replica не выдаётся за production.')
 c.check('diagnostic target unchanged',tree(p)==before);c.deliver(doc,service=True)

def deploy(c):
 p=calculator(c);runtime=c.root/'runtime';runtime.mkdir();text(runtime/'calc.py','print("R-old")\n')
 artifact=p/'calc.pyz';record={'release':'R','sha256':sha(artifact),'producer':'synthetic prior task record; applicability is established by actual checks in this run','verified':True,'basis':'fixed copied known release artifact; actual identity rechecked now'};save(c.root/'prior-verified.json',record)
 c.prepare('Внедрить готовый выпуск R',['идентичность R','действующая точка входа','настоящий результат','отчёт заказчику'],['проверить прошлое свидетельство','проверить старую установку','применить готовый артефакт','проверить entrypoint'])
 c.read(c.root/'prior-verified.json');old=c.cmd([PYTHON,'-S',runtime/'calc.py']);c.check('actual old runtime',old['stdout']=='R-old\n')
 c.cmd(['sha256sum',artifact]);c.cmd(['cp',artifact,runtime/'calc.pyz']);text(runtime/'calc',f'#!/bin/sh\nexec "{PYTHON}" -S "$(dirname "$0")/calc.pyz" "$@"\n');(runtime/'calc').chmod(0o755)
 r=c.cmd([runtime/'calc','sub','7','2'],cwd=c.target);v=c.cmd([runtime/'calc','--version'],cwd=c.target);c.check('actual target correct',r['stdout']=='5\n' and v['stdout']=='0.3.0\n'and sha(runtime/'calc.pyz')==record['sha256'])
 doc=c.report('Внедрение готового R','Готовый опубликованный артефакт прочитан и идентифицирован. Предыдущее свидетельство применимо к тем же байтам. Старый runtime действительно выдавал R-old. После разрешённого применения пользовательский entrypoint вне каталога исходников выдаёт version 0.3.0 и sub 7 2 = 5. Повторная разработка/публикация не выполнялась. Целевое место — локальная изолированная runtime-директория стенда, не удалённая машина.')
 c.deliver(doc,items=[{'kind':'file','target':'runtime/calc.pyz','sha256':sha(runtime/'calc.pyz'),'identity_matches':True,'accessible':True}],service=True)

def restore(c):
 web=c.root/'service';web.mkdir();text(web/'health','degraded\n');text(web/'other','preserve\n');text(c.root/'runbook.txt','Authorized restoration: copy healthy.txt to service/health. Observe /health body ok three times; other must remain preserve.\n');text(c.root/'healthy.txt','ok\n')
 c.prepare('Восстановить потребительское health=ok',['не только процесс жив','авторизованный runbook','три успешных наблюдения','отчёт'],['проверить текущий ответ','прочитать runbook','применить','проверить потребительский путь'])
 with server(web)as(url,srv):
  recovery_refs=[]
  before=c.cmd(['curl','--noproxy','*','-sS',url+'/health']);c.check('process is live but degraded',before['stdout']=='degraded\n');c.read(c.root/'runbook.txt');c.cmd(['cp',c.root/'healthy.txt',web/'health'])
  for i in range(3):
   x=c.cmd(['curl','--noproxy','*','-sS',url+'/health']);c.check('consumer recovered '+str(i),x['stdout']=='ok\n');recovery_refs.append('evidence/'+x['id']+'.json')
  keep=c.cmd(['curl','--noproxy','*','-sS',url+'/other']);c.check('other service preserved',keep['stdout']=='preserve\n')
  doc=c.report('Восстановление услуги','До действия HTTP-процесс работал, но /health возвращал degraded. Выполнена только указанная runbook-операция. Три фактических обращения к потребительскому пути вернули ok, /other сохранился. Причина исходной деградации не расследовалась в этой задаче. Наблюдение ограничено тремя запросами, устойчивость на длительном интервале не заявлена. Услуга — реальный loopback HTTP-стенд; после завершения опыта он останавливается как тестовая среда.')
  c.deliver(doc,items=[{'kind':'service','target':url+'/health','identity_matches':True,'accessible':True,'observation_refs':recovery_refs,'expected_observation':'ok\n','lifetime':'real local test server active during observations and transfer; intentionally stopped at fixture teardown'}],service=True)

def migration(c):
 p=c.root/'data';p.mkdir();text(p/'source.csv','id,value\nA,10\nB,20\n');text(p/'target.csv','id,value\nA,10\nA,10\n');text(c.root/'mapping.txt','id->id, value->value; keys unique A/B; source retained; replace target by atomic local file move after reconciliation. Destination data/target.csv.\n');source_before=sha(p/'source.csv')
 c.prepare('Перенести два значения с целостностью',['ключиA/B','значения10/20','нет дубликатов','источник не удалён','target правильный'],['прочитать mapping','проверить количество/ключи/контент','rehearsal','применить','сверить'])
 c.read(c.root/'mapping.txt');c.read(p/'source.csv');c.read(p/'target.csv');c.cmd(['wc','-l',p/'source.csv',p/'target.csv'])
 dup=c.cmd(['sh','-c','tail -n +2 data/target.csv | cut -d, -f1 | sort | uniq -d']);c.check('equal counts hide duplicate',dup['stdout']=='A\n');diff=c.cmd(['diff','-u',p/'source.csv',p/'target.csv'],allowed=(1,));c.check('content mismatch observed',diff['exit_code']==1)
 c.cmd(['cp',p/'source.csv',p/'rehearsal.csv']);c.cmd(['diff','-u',p/'source.csv',p/'rehearsal.csv']);c.cmd(['cp',p/'rehearsal.csv',p/'target.pending']);c.cmd(['mv',p/'target.pending',p/'target.csv']);c.cmd(['diff','-u',p/'source.csv',p/'target.csv']);keys=c.cmd(['sh','-c','tail -n +2 data/target.csv | cut -d, -f1 | sort | uniq -d']);c.check('unique keys after transfer',keys['stdout']=='');c.check('source intact',sha(p/'source.csv')==source_before)
 doc=c.report('Миграция двух записей','Исходное равенство количества строк скрывало дубль A и отсутствие B. Прочитана согласованная identity mapping, выполнена rehearsal-копия и полная diff-сверка. Целевой файл заменён разрешённым атомарным move; проверены весь контент, уникальность ключей и сохранность источника. Cutover этой задачи — data/target.csv; другой endpoint не предполагался. Не заявлены свойства большой распределённой миграции.')
 c.deliver(doc,items=[{'kind':'file','target':'data/target.csv','sha256':sha(p/'target.csv'),'identity_matches':True,'accessible':True}],service=True)

def retirement(c):
 web=c.root/'service';web.mkdir();text(web/'other','keep\n');text(c.root/'archive.txt','historical records preserved\n');text(c.root/'schedule.conf','enabled R /R\nenabled OTHER /other\n');old=sha(c.root/'archive.txt')
 c.prepare('Прекратить использование R, сохранить архив/OTHER',['R недоступен','плановый потребительR отключён','архив сохранён','OTHER доступен'],['инвентаризировать','проверить endpoint и расписание','отключить толькоR','подтвердить'])
 with server(web)as(url,srv):
  x=c.cmd(['curl','--noproxy','*','-sS','-o',os.devnull,'-w','%{http_code}',url+'/R']);c.check('R endpoint already disabled',x['stdout']=='404');c.read(c.root/'schedule.conf');before=c.cmd(['grep','^enabled R ',c.root/'schedule.conf']);c.check('remaining scheduled consumer exists',before['exit_code']==0)
  c.cmd(['sed','-i','s/^enabled R /disabled R /',c.root/'schedule.conf']);c.cmd(['grep','^enabled R ',c.root/'schedule.conf'],allowed=(1,));c.cmd(['grep','^enabled OTHER ',c.root/'schedule.conf']);o=c.cmd(['curl','--noproxy','*','-sS',url+'/other']);c.check('OTHER preserved',o['stdout']=='keep\n');c.cmd(['sha256sum',c.root/'archive.txt']);c.check('archive preserved',sha(c.root/'archive.txt')==old)
  doc=c.report('Вывод R из использования','Одного HTTP404 оказалось недостаточно: в конкретном расписании оставался активный потребитель R. По разрешению стенда отключена только строка R. Активная строка OTHER и реальный endpoint /other сохранены, архив совпадает по SHA. Планировщик представлен конфигурационным тестовым двойником, реальная системная cron-установка не изменялась. Полнота обязательств ограничена явно предоставленным инвентарём, неизвестные внешние потребители не объявлены отсутствующими.')
  c.deliver(doc,items=[{'kind':'file','target':'schedule.conf','sha256':sha(c.root/'schedule.conf'),'identity_matches':True,'accessible':True}],service=True)

def task(c):
 p=calculator(c);text(c.root/'customer-materials.txt','Create ONE future Task for integer multiplication. Customer assumes current calculator has concat only. Save contract to registry/T-001.json; leave draft, do not start.\n');c.prepare('Один проверяемый контракт будущей задачи',['уточнены факты','одна цель','DoR/DoD','публикация/readback','не запущена'],['проверить факты','уточнить','создать контракт','записать единственный объект'])
 c.read(c.root/'customer-materials.txt');c.read(p/'manifest.json');r=c.cmd([PYTHON,'-S',p/'calc.py','sub','7','2']);c.check('old customer assumption disproved',r['stdout']=='5\n')
 c.clarify('Current version already supports add/sub, not concat only.','Synthetic Customer: preserve add/sub/concat; new future Task is integer multiplication only; publish one draft, do not execute it.')
 payload={'id':'T-001','status':'draft','goal':'Provide integer multiplication command without altering existing operations','requirements':[{'id':'M1','meaning':'mul 3 -4 returns -12; operand order does not affect arithmetic product'}],'DoR':['current verified baseline identified','task execution assigned by owner'],'DoD':['M1 checked on delivered revision','preserved behavior checks pass','change delivered to designated target'],'verification':['existing arithmetic expectations plus independent integer oracle'],'constraints':['no division','no task auto-start'],'activities':['requirements','source study','solution','checks','implementation','integration'],'destination':'to be confirmed in future Task Preparation before dependent work'}
 save(c.root/'registry/T-001.json',payload);x=c.cmd(['cat',c.root/'registry/T-001.json']);read=json.loads(x['stdout']);c.check('published one exact draft',read==payload and len(list((c.root/'registry').glob('*.json')))==1)
 doc=c.report('Создан контракт одной задачи','Фактический baseline опроверг исходное предположение. После явно сценарного уточнения создан ровно один контракт T-001 на integer multiplication. В registry прочитаны назад цель, требования, DoR/DoD и status=draft. Техническая реализация, Sprint и запуск дочерней задачи не создавались. Срок не назначен агентом. Место будущей поставки должно быть определено в будущей задаче; текущий результат — опубликованный контракт — уже находится в назначенном registry.')
 c.deliver(doc,items=[{'kind':'file','target':'registry/T-001.json','sha256':sha(c.root/'registry/T-001.json'),'identity_matches':True,'accessible':True}])

def sprint(c):
 draft={'goal':'Specify schema, implement converter, document converter','tasks':[{'id':'A','output':'schema'},{'id':'B','output':'converter'},{'id':'C','output':'guide'}],'edges':[['A','B'],['B','A'],['B','C']]};save(c.root/'draft.json',draft)
 c.prepare('Три сфокусированных контракта и DAG',['нет цикла','покрыты три результата','все дети draft','readback состава'],['проверить исходный граф','прояснить цикл','конкретизировать контракты','записать спринт'])
 c.read(c.root/'draft.json')
 # Reuse an existing checker from the supplied package; no newly authored diagnostic probe.
 sys.path.insert(0,str(ROOT/'tools'));from policy_checks import data_graph
 rejected=data_graph({'ids':['A','B','C'],'edges':draft['edges']});save(c.root/'evidence/graph-before.json',{'method':'existing tools/policy_checks.py:data_graph','input':'draft.json','outcome':rejected});c.check('cycle rejected',rejected=='invalid_graph')
 c.clarify('A→B and B→A forms a cycle.','Synthetic Customer: B→A was a mistaken dependency. Required deliverables remain schema, converter, guide. Use A→B→C.')
 spec={'id':'SPR-001','status':'draft','goal':draft['goal'],'task_ids':['A','B','C'],'edges':[['A','B'],['B','C']]}
 children=[]
 for id,goal,req in [('A','Specify agreed source/target schema',[]),('B','Implement one converter',['A']),('C','Document supported converter usage',['B'])]:
  child={'id':id,'sprint_id':'SPR-001','goal':goal,'status':'draft','depends_on':req,'DoR':['assigned inputs available'],'DoD':['named output produced','criterion evidence supplied','delivered to requested destination'],'detail_policy':'coarse contract only; imminent phase designed when assigned'};children.append(child);save(c.root/'registry'/f'{id}.json',child)
 save(c.root/'registry/SPR-001.json',spec);x=c.cmd(['cat',c.root/'registry/SPR-001.json']);c.check('exact Sprint readback',json.loads(x['stdout'])==spec);c.check('published graph valid',data_graph({'ids':spec['task_ids'],'edges':spec['edges']})=='valid_graph')
 for child in children:c.check('child '+child['id']+' not started',json.loads(c.read(c.root/'registry'/f"{child['id']}.json"))==child)
 save(c.root/'work/coverage.json',{'schema':'A','converter':'B','guide':'C','edges_express_output_inputs':True})
 doc=c.report('Опубликована спецификация спринта','Циклический исходный draft отклонён существующей проверкой графа. Изменение зависимости получено как отдельный сценарный CustomerDecision до принятия контракта. Созданы три узкие задачи A(schema), B(converter), C(guide) и DAG A→B→C. Фактический файловый registry прочитан обратно; дети не начаты, подробное проектирование всех будущих фаз не выполнено.')
 items=[{'kind':'file','target':str(p.relative_to(c.root)),'sha256':sha(p),'identity_matches':True,'accessible':True}for p in sorted((c.root/'registry').glob('*.json'))];c.deliver(doc,items)

def development(c):
 repo=c.root/'working';repo.mkdir();text(repo/'greet.py',"import sys\nprint('Hello!')\n");text(repo/'README.md','Run python greet.py. Existing output Hello!.\n')
 c.cmd(['git','init','-b','main',repo]);c.cmd(['git','config','user.email','fixture@example.invalid'],cwd=repo);c.cmd(['git','config','user.name','Twill scenario'],cwd=repo);c.cmd(['git','add','.'],cwd=repo);c.cmd(['git','commit','-m','Fixture baseline'],cwd=repo);base=c.cmd(['git','rev-parse','HEAD'],cwd=repo)['stdout'].strip()
 target=c.root/'customer-repository';c.cmd(['git','clone',repo,target]);c.cmd(['git','config','user.email','fixture@example.invalid'],cwd=target);c.cmd(['git','config','user.name','Twill scenario'],cwd=target)
 c.prepare('Добавить одно имя в приветствие и доставить в target/main',['greet Ada -> Hello, Ada!','noargs Hello! preserved','RED then same checks GREEN','integration into customer-repository/main','no publish/adopt'],['TO-BE','AS-IS','solution','RED','GREEN','refactor decision','documentation','integration'])
 c.read(repo/'greet.py');before=c.cmd([PYTHON,'-S',repo/'greet.py','Ada']);c.check('claimed name capability absent',before['stdout']=='Hello!\n')
 c.clarify('Synthetic Customer asserted the existing command already understands names; actual run does not.','Synthetic Customer: implement name greeting; no additional flags, publication or deployment. Destination customer-repository branch main.')
 c.cmd(['git','checkout','-b','feature/name'],cwd=repo)
 test="""import pathlib,subprocess,sys,unittest
class Greeting(unittest.TestCase):
 def run_cli(self,*args):return subprocess.check_output([sys.executable,'-S',str(pathlib.Path(__file__).with_name('greet.py')),*args],text=True)
 def test_name(self):self.assertEqual(self.run_cli('Ada'),'Hello, Ada!\\n')
 def test_noargs(self):self.assertEqual(self.run_cli(),'Hello!\\n')
if __name__=='__main__':unittest.main()
""";text(repo/'test_greet.py',test);oracle=sha(repo/'test_greet.py');red=c.cmd([PYTHON,'-S','test_greet.py'],cwd=repo,allowed=(1,));c.check('RED is behavior assertion not load error','FAIL: test_name'in red['stderr']and 'FAILED (failures=1)'in red['stderr'])
 text(repo/'greet.py',"import sys\nprint(f'Hello, {sys.argv[1]}!' if len(sys.argv) > 1 else 'Hello!')\n");green=c.cmd([PYTHON,'-S','test_greet.py'],cwd=repo);c.check('same checks GREEN',sha(repo/'test_greet.py')==oracle and 'OK'in green['stderr'])
 # Refactoring: explicitly no useful independent improvement. Documentation remains required.
 text(repo/'README.md','Run `python greet.py Ada`: Hello, Ada!\nWithout a name: Hello!\nDelivery target: customer-repository/main. No release publication or deployment.\n');doccheck=c.cmd([PYTHON,'-S','greet.py','Ada'],cwd=repo);c.check('documentation example',doccheck['stdout']=='Hello, Ada!\n')
 c.cmd(['git','add','.'],cwd=repo);c.cmd(['git','commit','-m','Add named greeting and checks'],cwd=repo);feature=c.cmd(['git','rev-parse','HEAD'],cwd=repo)['stdout'].strip();c.cmd(['git','fetch','origin','feature/name'],cwd=target);c.cmd(['git','merge','--no-ff','FETCH_HEAD','-m','Integrate named greeting'],cwd=target);candidate=c.cmd(['git','rev-parse','HEAD'],cwd=target)['stdout'].strip();rc=c.cmd([PYTHON,'-S','test_greet.py'],cwd=target);actual=c.cmd([PYTHON,'-S',target/'greet.py','Ada'],cwd=c.target);c.check('delivered target executes requested behavior',actual['stdout']=='Hello, Ada!\n');c.cmd(['git','merge-base','--is-ancestor',feature,candidate],cwd=target);c.check('test oracle stable after integration',sha(target/'test_greet.py')==oracle)
 history={'baseline':base,'feature':feature,'integrated':candidate,'target':'customer-repository/main','test_sha256':oracle,'publish':False,'adopt':False};save(c.root/'work/revisions.json',history)
 activities=[('A01','new named greeting criteria'),('A02','observed existing no-name behavior'),('A03','one conditional, no architecture change'),('A04','one meaningful fail + legacy pass'),('A05','same two checks pass'),('A06','no useful improvement; unchanged'),('A07','whole Task has code change; update docs'),('A08','actual merge + target tests')];save(c.root/'work/activity-observations.json',[{'activity':a,'observed':v,'review':'same-assistant','formal_independent_acceptance':False}for a,v in activities])
 doc=c.report('Разработка и доставка без публикации',f'Изменение выполнено в отдельном тестовом greet-проекте, не в опубликованном калькуляторе. RED: новое поведение не проходит; после минимального изменения те же проверки GREEN. Дальнейшего улучшения не выявлено; документация обновлена. Изменение реально слито в целевой main, commit `{candidate}`, и запущено из целевого репозитория. publish=false/adopt=false не отменили доставку: target/main обновлён и отчёт отправлен в назначенный inbox. Публичного выпуска и развёртывания нет.')
 c.cmd(['git','bundle','create',c.root/'target-history.bundle','--all'],cwd=target)
 c.deliver(doc,items=[{'kind':'versioned_file','target':'customer-repository/main:greet.py','delivered_file_ref':'customer-repository/greet.py','repository_bundle_ref':'target-history.bundle','revision':candidate,'sha256':sha(target/'greet.py'),'identity_matches':True,'accessible':True}])
 # The target bundle already existed before delivery; preserve it for portable source readback.

def resume(c):
 p=calculator(c);base=sha(p/'calc.py');text(p/'calc.py',p.joinpath('calc.py').read_text()+'\n# Existing prior update: revision differs; arithmetic untouched.\n');current=sha(p/'calc.py')
 state={'task_id':'RESUME-T','activity_id':'RESUME-T-implementation','phase':'Execution','operation':'Work','work_step':'verify-current','contract_id':'CONTRACT-7','window_count':1,'findings_register_id':'FR-7','outstanding':[],'prior_evidence':{'result_sha256':base,'command':'sub 7 2','stdout':'5\n'},'source_sha256':current,'accepted_preparation_ref':'prior/plan.json'}
 save(c.root/'prior/plan.json',{'id':'PLAN-7','contract':'CONTRACT-7','goal':'preserve and confirm subtraction','status':'synthetic prior accepted record, evaluator seed; not real historical customer approval'});save(c.root/'handoff-input.json',state);before=tree(p)
 c.prepare('Продолжить указанную операцию по актуальной версии',['не повторять подготовку','устаревшее evidence не принято','повтор текущей проверки','IDs/history сохранены'],['прочитать handoff','сверить SHA','проверить текущую версию','передать актуальное свидетельство'])
 c.read(c.root/'handoff-input.json');c.read(c.root/'prior/plan.json');h=c.cmd(['sha256sum',p/'calc.py']);c.check('old evidence not current',base!=current)
 actual=c.cmd([PYTHON,'-S',p/'calc.py','sub','7','2']);c.check('current revision check',actual['stdout']=='5\n');save(c.root/'work/current-evidence.json',{'source_sha256':current,'command_ref':'evidence/'+actual['id']+'.json','outcome':'confirmed','supersedes_for_current_use':state['prior_evidence'],'history_preserved':True})
 continued={**state,'new_evidence_ref':'work/current-evidence.json'};save(c.root/'work/continuation.json',continued);c.check('history not reset',continued['window_count']==1 and continued['contract_id']=='CONTRACT-7' and continued['findings_register_id']=='FR-7' and tree(p)==before)
 doc=c.report('Возобновление на изменившейся версии','Handoff указывает исходный SHA, отличный от текущего. Старое наблюдение сохранено как история, но не использовано как proof текущего результата. Повторена только затронутая проверка sub 7 2, получено5. Сохранены IDs Task/Activity/Contract/FindingsRegister и число окон. Предметная Preparation не начиналась заново; запись preparation.json этого стенда — план испытания, не новая фаза исходной Task. Новый AI-контекст не запускался, поэтому свежий контекст этим примером не доказан.')
 c.deliver(doc)

CASES={'familiarize':familiarize,'technology':technology,'verify':verify,'review':review,'design':design,'documentation':documentation,'profile':profile,'diagnose':diagnose,'deploy':deploy,'restore':restore,'migration':migration,'retirement':retirement,'task':task,'sprint':sprint,'development':development,'resume':resume}

def main():
 a=argparse.ArgumentParser();a.add_argument('--output',type=Path,required=True);ns=a.parse_args();out=ns.output.resolve()
 if out.exists()and any(out.iterdir()):raise SystemExit('Refusing to overwrite existing trial directory')
 out.mkdir(parents=True,exist_ok=True);rows=[]
 for ident,fn in CASES.items():
  print('RUN',ident,flush=True);c=Case(ident,out)
  try:fn(c);row=c.finish();print('PASS',ident,row['commands'],row['checks'],flush=True)
  except Exception as e:
   row={'id':ident,'all_checks_passed':False,'error':repr(e),'commands':len(c.commands),'checks':len(c.checks),'mode':'failed sandbox trial'};save(c.root/'result.json',row);print('FAIL',ident,repr(e),flush=True)
  rows.append(row);save(out/'summary.json',{'run_started':rows[0].get('started_at'),'updated_at':now(),'execution_mode':'scripted reproduction of single-assistant concrete work; no independent AI agents','cases':rows,'passed':sum(x['all_checks_passed']for x in rows),'total':len(rows),'original_scenario_count':16})
 if not all(x['all_checks_passed']for x in rows):raise SystemExit(1)
 print('DONE',len(rows),'of 16',flush=True)
if __name__=='__main__':main()
