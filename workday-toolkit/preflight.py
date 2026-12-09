#!/usr/bin/env python3
"""No network/admin/install: validate this prototype in the actual local OS."""
import datetime,json,os,platform,sqlite3,subprocess,sys,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
for stream in (sys.stdout,sys.stderr):
 if hasattr(stream,'reconfigure'):stream.reconfigure(encoding='utf-8',errors='replace')
checks=[]
def record(name,ok,detail):checks.append({'name':name,'passed':bool(ok),'detail':detail});print(('PASS ' if ok else 'FAIL ')+name)
record('python_3_9_or_later',sys.version_info>=(3,9),sys.version.split()[0])
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'unicode.txt';p.write_text('Báo cáo tiến độ tiếng Việt',encoding='utf-8');record('utf8_file_readback',p.read_text(encoding='utf-8')=='Báo cáo tiến độ tiếng Việt','Temporary directory only')
 c=sqlite3.connect(Path(d)/'temp.sqlite3');c.execute('create table demo(id text)');c.execute('insert into demo values (?)',('kiểm thử',));c.commit();record('sqlite_readback',c.execute('select id from demo').fetchone()[0]=='kiểm thử',sqlite3.sqlite_version);c.close()
env={**os.environ,'PYTHONUTF8':'1','PYTHONIOENCODING':'utf-8','PYTHONDONTWRITEBYTECODE':'1'}
for path in ['../company-agent-kit/tools/monitor/test_monitor.py','../company-agent-kit/tools/monitor/test_handoff.py','../company-agent-kit/tools/monitor/test_shared_entrypoint.py','morning/reference/test_reference.py']:
 try:
  r=subprocess.run([sys.executable,'-X','utf8',str(ROOT/path)],cwd=ROOT,env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=60)
  record(path,r.returncode==0,(r.stdout+r.stderr)[-2500:])
 except (OSError,subprocess.TimeoutExpired) as e:record(path,False,str(e))
try:import curses;curses_available=True
except ImportError:curses_available=False
result={'checked_at':datetime.datetime.now().astimezone().isoformat(),'platform':platform.platform(),'python':sys.version,'checks':checks,'all_checks_passed':all(c['passed'] for c in checks),'windows_native_tested':platform.system()=='Windows','windows_checks_passed':platform.system()=='Windows' and all(c['passed'] for c in checks),'curses_importable':curses_available,'tui_interaction_tested':False,'notes':['This report reflects this OS only.','Importable curses does not prove interactive UI quality.','No connectors, admin actions, software installation or provider requests.']}
report=ROOT/'preflight-report.json';report.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('report: '+str(report));print('Windows native: '+str(result['windows_native_tested']));sys.exit(0 if result['all_checks_passed'] else 1)
