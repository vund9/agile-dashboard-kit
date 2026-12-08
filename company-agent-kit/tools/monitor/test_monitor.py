import importlib.util,tempfile,os,sqlite3,pathlib
P=str(pathlib.Path(__file__).resolve().parent/'monitor.py')
with tempfile.TemporaryDirectory() as d:
 os.environ['WORKDAY_MONITOR_HOME']=d;os.environ['WORKDAY_MONITOR_NO_NOTE']='1'
 spec=importlib.util.spec_from_file_location('monitor',P);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 c=m.connect();t=m.now()
 c.execute('insert into jobs values (?,?,?,?,?,?,?,?,?,?)',('one','Task, Unicode tiếng Việt','starting',t,t,None,None,None,None,'Tạo task'));c.commit()
 m.update(c,'one',state='running',detail='Agent bắt đầu')
 m.update(c,'one',state='failed',detail='Lỗi test')
 # Separate writers must be captured even if they don't call monitor.update.
 other=sqlite3.connect(m.DB);other.execute("update jobs set state='superseded',detail='Thay bằng task two' where id='one'");other.commit();other.close()
 rows=c.execute('select kind,old_state,new_state from job_events order by seq').fetchall()
 assert rows==[('created',None,'starting'),('updated','starting','running'),('updated','running','failed'),('updated','failed','superseded')],rows
 c.close();c=m.connect();assert c.execute('select count(*) from job_events').fetchone()[0]==4
 # Updated timestamp alone must not flood the timeline.
 m.update(c,'one',updated=t);assert c.execute('select count(*) from job_events').fetchone()[0]==4
 assert 'failed → superseded' in '\n'.join(m.event_lines(c,'one'))
 assert m.FILTERS['0'][1] is None and 'blocked' in m.FILTERS['3'][1]
 # Existing DB gains honest baseline once only.
 c.execute('drop trigger jobs_event_insert');c.execute('insert into jobs values (?,?,?,?,?,?,?,?,?,?)',('legacy','Cũ','completed',t,t,None,0,None,None,'Cũ'));c.commit();c.close()
 c=m.connect();assert c.execute("select kind,old_state from job_events where job_id='legacy'").fetchall()==[('baseline',None)]
 c.close();c=m.connect();assert c.execute("select count(*) from job_events where job_id='legacy'").fetchone()[0]==1
 c.execute("insert into jobs values (?,?,?,?,?,?,?,?,?,?)",('manual','Ghi tay','running','2020-01-01T00:00:00+07:00',t,None,None,None,None,'Đang được kiểm tra thủ công'));c.commit()
 m.reconcile(c);assert c.execute("select state from jobs where id='manual'").fetchone()[0]=='running'
 assert all('Ghi tay' not in line for line in m.event_lines(c,'one'))
 print('PASS: transitions, separate SQL writer, no duplicate baseline, no timestamp spam, filters, history Unicode')
