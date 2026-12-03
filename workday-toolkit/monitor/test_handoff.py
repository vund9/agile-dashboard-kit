"""Portable CLI acceptance tests; all data stays in temporary folders."""
import os,sys,json,sqlite3,subprocess,tempfile,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
 env={**os.environ,'WORKDAY_MONITOR_HOME':tmp,'WORKDAY_MONITOR_NO_NOTE':'1'}
 def cli(*args,code=0):
  p=subprocess.run([sys.executable,str(ROOT/'monitor.py'),*args],env=env,cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
  assert p.returncode==code,(args,p.returncode,p.stdout,p.stderr)
  return p.stdout
 cli('record','--id','manual','--name','Claude | kiểm thử','--reason','Bắt đầu')
 cli('record','--id','manual','--name','duplicate','--reason','trùng',code=1)
 cli('transition','manual','--state','completed','--reason','xong',code=2)
 cli('transition','manual','--state','completed','--reason','xong','--evidence','   ',code=2)
 cli('transition','manual','--state','blocked','--reason','Thiếu fixture')
 cli('transition','manual','--state','running','--reason','Có fixture')
 cli('transition','manual','--state','completed','--reason','Test pass','--evidence','Đã chạy acceptance fixture trong thư mục tạm')
 assert 'blocked' in cli('history','manual')
 con=sqlite3.connect(Path(tmp)/'jobs.sqlite3')
 assert con.execute("select state from jobs where id='manual'").fetchone()[0]=='completed'
 n=con.execute('select count(*) from job_events').fetchone()[0]
 con.execute("update jobs set state='failed' where id='manual'");con.rollback()
 assert con.execute('select count(*) from job_events').fetchone()[0]==n
 assert con.execute("select state from jobs where id='manual'").fetchone()[0]=='completed'
 for fail in (False,True):
  args=['start','--name','Demo fail' if fail else 'Demo success','--',sys.executable,str(ROOT/'demo_task.py')]+(['--fail'] if fail else [])
  out=cli(*args);job=json.loads(next(x[4:] for x in out.splitlines() if x.startswith('id: ')))
  cli('transition',job,'--state','completed','--reason','override','--evidence','not allowed',code=1)
  stop=time.monotonic()+20
  while time.monotonic()<stop:
   row=con.execute('select state,exit_code,log_path from jobs where id=?',(job,)).fetchone()
   if row[0] in ('completed','failed'):break
   time.sleep(.1)
  assert row[:2]==(('failed',7) if fail else ('completed',0)),row
  assert 'WORKDAY_PROGRESS' in cli('log',job)
  assert 'running' in cli('history',job)
 assert 'total: 3' in cli('status')
 con.close()
print('PASS: portable CLI evidence guard, duplicate ID, rollback, worker success/failure, log, timeline, totals')
