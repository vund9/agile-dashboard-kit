#!/usr/bin/env python3
"""Theo dõi các lệnh được chạy qua monitor; không tự theo dõi chat/agent khác."""
import argparse,datetime,json,os,re,shlex,shutil,sqlite3,subprocess,sys,time,uuid
from pathlib import Path

VERSION='0.6.4-review'
# UTF-8 console/pipe output for Windows and consistent child worker/test encoding.
os.environ['PYTHONIOENCODING']='utf-8'
for _stream in (sys.stdout,sys.stderr):
 if hasattr(_stream,'reconfigure'):_stream.reconfigure(encoding='utf-8',errors='replace')
BASE=Path(os.environ.get('WORKDAY_MONITOR_HOME',str(Path(__file__).resolve().parent/'monitor-data'))).expanduser()
DB=BASE/'jobs.sqlite3'
VAULT_NOTE=Path(os.environ.get('WORKDAY_MONITOR_NOTE', str(BASE/'monitor-status.md'))).expanduser()

def now():return datetime.datetime.now().astimezone().isoformat(timespec='seconds')
def connect():
 BASE.mkdir(parents=True,exist_ok=True); c=sqlite3.connect(DB,timeout=15)
 c.execute('CREATE TABLE IF NOT EXISTS jobs (id TEXT PRIMARY KEY, name TEXT NOT NULL, state TEXT NOT NULL, created TEXT NOT NULL, updated TEXT NOT NULL, pid INTEGER, exit_code INTEGER, command TEXT, log_path TEXT, detail TEXT)');c.execute("CREATE TABLE IF NOT EXISTS job_events (seq INTEGER PRIMARY KEY AUTOINCREMENT, job_id TEXT NOT NULL, recorded TEXT NOT NULL, kind TEXT NOT NULL, old_state TEXT, new_state TEXT NOT NULL, detail TEXT, previous_detail TEXT)")
 c.execute("CREATE INDEX IF NOT EXISTS events_job ON job_events(job_id,seq)")
 # Baselines record what is observable now; they do not reconstruct missing history.
 c.execute("INSERT INTO job_events(job_id,recorded,kind,old_state,new_state,detail) SELECT id,?,'baseline',NULL,state,detail FROM jobs WHERE NOT EXISTS(SELECT 1 FROM job_events WHERE job_id=jobs.id)",(now(),))
 c.execute("""CREATE TRIGGER IF NOT EXISTS jobs_event_insert AFTER INSERT ON jobs BEGIN
 INSERT INTO job_events(job_id,recorded,kind,old_state,new_state,detail) VALUES(NEW.id,strftime('%Y-%m-%dT%H:%M:%fZ','now'),'created',NULL,NEW.state,NEW.detail); END""")
 c.execute("""CREATE TRIGGER IF NOT EXISTS jobs_event_update AFTER UPDATE ON jobs
 WHEN OLD.state IS NOT NEW.state OR OLD.detail IS NOT NEW.detail OR OLD.name IS NOT NEW.name OR OLD.exit_code IS NOT NEW.exit_code
 BEGIN INSERT INTO job_events(job_id,recorded,kind,old_state,new_state,detail,previous_detail)
 VALUES(NEW.id,strftime('%Y-%m-%dT%H:%M:%fZ','now'),'updated',OLD.state,NEW.state,NEW.detail,OLD.detail); END""")
 c.commit();return c

def services():
 # Optional explicit process patterns; no home-machine integrations by default.
 raw=os.environ.get('WORKDAY_MONITOR_SERVICE_PATTERNS','')
 if not raw:return {}
 try:
  patterns=json.loads(raw)
  if not isinstance(patterns,dict) or not all(isinstance(k,str) and isinstance(v,str) and v for k,v in patterns.items()):return None
  if os.name=='nt':return None  # Explicitly unsupported; do not invent service state.
  p=subprocess.run(['ps','-axo','command='],capture_output=True,text=True,timeout=5,check=True)
  return {name:any(pattern in line for line in p.stdout.splitlines()) for name,pattern in patterns.items()}
 except (ValueError,OSError,subprocess.SubprocessError):return None

def publish(c):
 if os.environ.get('WORKDAY_MONITOR_NO_NOTE')=='1':return
 marker='<!-- bản mẫu quản lý-monitor-generated -->'
 try:
  if not VAULT_NOTE.parent.is_dir():return
  if VAULT_NOTE.exists() and not VAULT_NOTE.read_text(encoding='utf-8').startswith(marker):return
  rows=c.execute('SELECT id,name,state,updated,detail FROM jobs ORDER BY created DESC').fetchall()
  lines=[marker,'# Monitor công việc','',f'Cập nhật: {now()}','', 'Theo dõi lệnh chạy qua monitor và lịch sử được ghi nhận thủ công. Không tự theo dõi agent Codex, Bionic hoặc Roo. Nếu worker bị dừng bất thường, mở monitor trong Terminal để kiểm tra lại.','']
  svc=services()
  lines.extend(['## Dịch vụ', 'Đây là trạng thái tiến trình, không chứng minh agent đang làm việc hoặc Discord đã kết nối.'])
  if svc is None:lines.append('- Không kiểm tra được tiến trình.')
  else:
   for name,up in svc.items():lines.append(f'- {name}: '+('đang mở' if up else 'không thấy tiến trình'))
  lines.append('')
  for id,name,state,updated,detail in rows:
   lines.extend([f'## {name}',f'- Trạng thái: **{state}**',f'- Cập nhật: {updated}',f'- Mã: `{id}`',f'- Chi tiết: {detail or "Chưa có"}',''])
  if not rows:lines.append('Chưa có job nào được đăng ký.')
  lines.extend(['', '## Mở bảng theo dõi trong Terminal', '', '```bash', 'python3 '+shlex.quote(str(Path(__file__).resolve()))+' watch', '```', '', 'Nhấn Ctrl+C để đóng bảng. Xem chi tiết bằng cách thay `watch` bằng `show <mã>`; xem log bằng `log <mã> --follow`.',''])
  tmp=VAULT_NOTE.with_name('.bản mẫu quản lý-monitor-'+uuid.uuid4().hex+'.tmp')
  tmp.write_text('\n'.join(lines),encoding='utf-8');os.replace(tmp,VAULT_NOTE)
 except OSError as e:
  print('warning: Không cập nhật được ghi chú trạng thái: '+str(e),file=sys.stderr)

def update(c,id,**kw):
 kw['updated']=now();c.execute('UPDATE jobs SET '+','.join(k+'=?' for k in kw)+' WHERE id=?',(*kw.values(),id));c.commit();publish(c)

def running(pid,id):
 if not pid:return False
 try:
  s=subprocess.run(['ps','-p',str(pid),'-o','command='],capture_output=True,text=True,timeout=3)
  return s.returncode==0 and '_worker' in s.stdout and id in s.stdout
 except (OSError,subprocess.SubprocessError):return False

def reconcile(c):
 if os.name=='nt':return  # Worker exit updates remain automatic; liveness reconciliation needs platform support.
 for id,pid,state,created in c.execute("SELECT id,pid,state,created FROM jobs WHERE state IN ('starting','running') AND command IS NOT NULL").fetchall():
  age=(datetime.datetime.now().astimezone()-datetime.datetime.fromisoformat(created)).total_seconds()
  if age>10 and not running(pid,id):update(c,id,state='interrupted',detail='Tiến trình theo dõi không còn chạy; kiểm tra log và kết quả trước khi chạy lại.')

def encode(v):return json.dumps(v,ensure_ascii=False)
def show(c,watch=False):
 reconcile(c);publish(c);rows=c.execute('SELECT id,name,state,updated,detail FROM jobs ORDER BY created DESC').fetchall()
 if watch and sys.stdout.isatty():print('\033[2J\033[H',end='')
 print('bin: '+encode(str(Path(__file__).resolve())))
 print('description: Theo dõi lệnh chạy qua monitor và lịch sử ghi nhận thủ công; không tự theo dõi agent Codex, Bionic hoặc Roo.')
 print('updated: '+encode(now()))
 print('total: '+str(len(rows)))
 print('counts: '+encode(dict(c.execute('SELECT state,count(*) FROM jobs GROUP BY state'))))
 svc=services()
 if svc is None:print('services: unavailable')
 else:
  print('services['+str(len(svc))+']{name,process}:')
  for name,up in svc.items():print('  '+encode(name)+','+('running' if up else 'not_detected'))
 print('services_note: Tiến trình đang mở không chứng minh có job đang chạy hoặc dịch vụ kết nối được.')
 print('jobs['+str(len(rows))+']{id,name,state,updated}:')
 for id,name,state,updated,detail in rows:print('  '+','.join(encode(x or '') for x in (id,name,state,updated)))
 if not rows:print('message: Chưa có job nào được đăng ký.')
 print('help: Xem chi tiết bằng python3 '+shlex.quote(str(Path(__file__).resolve()))+' show <id>')
 sys.stdout.flush()

def progress_snapshot(log):
 if not log:return {}
 try:
  with open(log,'rb') as f:
   f.seek(0,os.SEEK_END);size=f.tell();f.seek(max(0,size-16384))
   lines=f.read().decode('utf-8','replace').splitlines()
  for line in reversed(lines):
   if line.startswith('WORKDAY_PROGRESS '):
    v=json.loads(line[len('WORKDAY_PROGRESS '):])
    return v if isinstance(v,dict) else {}
   match=re.search(r'Đang tìm peer; đã tải ([0-9.]+) %; peer: ([0-9]+)',line)
   if match:return {'progress_pct':float(match.group(1)),'peers':int(match.group(2))}
 except (OSError,ValueError,TypeError):pass
 return {}

def dashboard(c):
 reconcile(c)
 width=max(42,min(shutil.get_terminal_size((110,30)).columns,150))
 tty=sys.stdout.isatty()
 colors={'purple':'\033[35m','green':'\033[32m','yellow':'\033[33m','red':'\033[31m','dim':'\033[2m','reset':'\033[0m'}
 def color(text,name):return colors[name]+str(text)+colors['reset'] if tty else str(text)
 def clean(text):return ''.join(ch if ch.isprintable() else ' ' for ch in str(text or ''))
 def section(title):
  title=' '+title+' '
  print(color('──'+title+'─'*max(0,width-len(title)-2),'purple'))
 if tty:print('\033[2J\033[H',end='')
 print(color('  WORKDAY / JOB MONITOR  v'+VERSION,'purple')+'   '+now())
 print('  Cập nhật mỗi vài giây  ·  Nhấn Ctrl+C để đóng')
 print()
 svc=services();section('DỊCH VỤ')
 if svc is None: print('  Không kiểm tra được tiến trình.')
 else:
  for name,up in svc.items():
   print('  '+color('●','green' if up else 'yellow')+' '+name.ljust(23)+('đang mở' if up else 'không thấy tiến trình'))
 print('  '+color('Tiến trình đang mở không xác nhận agent đang làm việc.', 'dim'))
 print()
 section('CÔNG VIỆC')
 rows=c.execute('SELECT id,name,state,updated,detail,log_path FROM jobs ORDER BY created DESC LIMIT 10').fetchall()
 if not rows:print('  Chưa có job nào được đăng ký.')
 labels={'starting':('KHỞI TẠO','yellow'),'running':('ĐANG CHẠY','green'),'completed':('HOÀN TẤT','green'),'failed':('LỖI','red'),'blocked':('BỊ KẸT','yellow'),'interrupted':('GIÁN ĐOẠN','red'),'superseded':('ĐÃ THAY THẾ','dim')}
 for id,name,state,updated,detail,log in rows:
  label,tone=labels.get(state,(state,'yellow'))
  symbol='◐◓◑◒'[int(time.monotonic()*2)%4] if state in ('starting','running') else '●'
  print('  '+color(symbol+' '+label,tone)+'  '+clean(name)[:max(15,width-35)]+'  ['+id+']')
  snapshot=progress_snapshot(log)
  if snapshot and state not in ('starting','running'):print('    '+color('Số liệu cuối trước khi dừng','dim'))
  pct=snapshot.get('progress_pct')
  if isinstance(pct,(int,float)) and not isinstance(pct,bool) and 0<=pct<=100:
   n=20;filled=round(pct*n/100)
   print('    '+color('█'*filled,tone)+color('░'*(n-filled),'dim')+'  '+f'{pct:g}%')
  else:
   print('    '+color('░'*20,'dim')+'  Chưa có % tiến độ')
  fields=[]
  retry=snapshot.get('retry_count')
  if isinstance(retry,int) and not isinstance(retry,bool) and retry>=0:fields.append('Thử lại: '+str(retry))
  else:fields.append('Thử lại: chưa có số liệu')
  peers=snapshot.get('peers')
  if isinstance(peers,int) and not isinstance(peers,bool) and peers>=0:fields.append('Peer: '+str(peers))
  print('    '+'  ·  '.join(fields))
  message=clean((snapshot.get('message') if state in ('starting','running') else None) or detail)
  if message:print('    '+message[:max(25,width-7)]+('…' if len(message)>max(25,width-7) else ''))
  print('    '+color('Cập nhật '+updated+'  ·  log '+id,'dim'))
  print()
 section('PHẠM VI THEO DÕI')
 print('  Job chạy qua monitor tự cập nhật; lịch sử được ghi nhận thủ công.')
 print('  Chưa tự đọc tiến độ agent Bionic, Roo hay Codex.')
 print('  Chi tiết: python3 '+str(Path(__file__).resolve())+' show <mã>')
 sys.stdout.flush()

def neo_music_snapshot():
 # No personal/media database adapters are included in this portable build.
 return [],None

def event_lines(c,job_id):
 rows=c.execute('SELECT recorded,kind,old_state,new_state,detail FROM job_events WHERE job_id=? ORDER BY seq DESC',(job_id,)).fetchall()
 lines=[]
 for recorded,kind,old,new,detail in rows:
  try:
   stamp=datetime.datetime.fromisoformat(recorded.replace('Z','+00:00')).astimezone(datetime.timezone(datetime.timedelta(hours=7))).strftime('%d/%m %H:%M:%S')
  except ValueError:stamp=recorded
  action=('Mốc bắt đầu theo dõi: '+new+' (không có lịch sử trước đó)') if kind=='baseline' else ((old or 'mới')+' → '+new)
  lines.extend([stamp+'  '+action, '  '+str(detail or 'Chưa có chi tiết')])
 return lines or ['Chưa có lịch sử cho mã này.']

FILTERS={'0':('TẤT CẢ',None),'1':('ĐANG CHẠY',{'starting','running'}),'2':('HOÀN TẤT',{'completed'}),'3':('BỊ KẸT',{'blocked'}),'4':('LỖI / GIÁN ĐOẠN',{'failed','interrupted'}),'5':('ĐÃ THAY THẾ',{'superseded'}),'6':('NGUỒN NGOÀI',{'external'}),'n':('CẦN XỬ LÝ',{'starting','running','blocked','failed','interrupted'})}

def interactive(c, interval):
 import curses
 def run(screen):
  try:curses.curs_set(0)
  except curses.error:pass
  curses.use_default_colors()
  if curses.has_colors():
   curses.start_color()
   for n,fg in ((1,curses.COLOR_MAGENTA),(2,curses.COLOR_GREEN),(3,curses.COLOR_YELLOW),(4,curses.COLOR_RED),(5,curses.COLOR_CYAN)):
    curses.init_pair(n,fg,-1)
  screen.keypad(True);screen.timeout(200)
  selected=0;offset=0;last_refresh=0;rows=[];all_rows=[];svc=None;neo={};neo_error=None;query='';searching=False;show_log=False;show_history=True;filter_key='0';panel=None;panel_offset=0
  def put(y,x,text,style=0):
   h,w=screen.getmaxyx()
   if y<0 or y>=h or x>=w-1:return
   try:screen.addnstr(y,x,str(text),max(0,w-x-1),style)
   except curses.error:pass
  def col(n):return curses.color_pair(n) if curses.has_colors() else 0
  while True:
   tick=time.monotonic()
   if tick-last_refresh>=interval:
    reconcile(c);svc=services()
    all_rows=c.execute('SELECT id,name,state,updated,detail,log_path FROM jobs ORDER BY created DESC').fetchall()
    items,neo_error=neo_music_snapshot();neo={x['id']:x for x in items}
    for item in items:
     size=(f"{item['downloaded']/1048576:.1f} / {item['total']/1048576:.1f} MiB" if item['total'] and item['downloaded'] is not None else 'Chưa có kích thước hoặc metadata')
     all_rows.append((item['id'],'Nguồn ngoài: '+item['name'],'external','Bản ghi nguồn ngoài',size+'; dữ liệu được lưu, không xác nhận đang tải hoặc seed/peer.',None))
    last_refresh=tick
   allowed=FILTERS[filter_key][1]
   visible=[row for row in all_rows if (row[2]!='external' if allowed is None else row[2] in allowed)]
   rows=[row for row in visible if query.casefold() in ' '.join(str(v or '') for v in row[:5]).casefold()]
   selected=min(selected,max(0,len(rows)-1))
   h,w=screen.getmaxyx();screen.erase()
   put(0,1,'WORKDAY / JOB MONITOR  v'+VERSION,col(1)|curses.A_BOLD)
   counts={}
   for row in all_rows:
    if row[2]!='external':counts[row[2]]=counts.get(row[2],0)+1
   put(1,1,f"Tổng {sum(counts.values())} | Chạy {counts.get('running',0)+counts.get('starting',0)} | Xong {counts.get('completed',0)} | Kẹt {counts.get('blocked',0)} | Lỗi {counts.get('failed',0)+counts.get('interrupted',0)} | Thay thế {counts.get('superseded',0)}",col(5))
   put(3,1,'DỊCH VỤ',col(1)|curses.A_BOLD)
   if svc is None:put(4,2,'Không kiểm tra được tiến trình',col(3))
   else:
    text='   '.join(('● ' if up else '○ ')+name+(': mở' if up else ': không thấy') for name,up in svc.items())
    put(4,2,text)
   put(5,2,'Chỉ gồm task đã đăng ký · 0 tất cả  1 chạy  2 xong  3 kẹt  4 lỗi  5 thay thế  6 ngoài',curses.A_DIM)
   count_text=f'   ·   {FILTERS[filter_key][0]}: {len(rows)} mục'
   put(6,1,('TÌM: '+query+'_' if searching else ('Tìm: '+query if query else '/ để tìm'))+count_text,col(5))
   put(7,1,'CÔNG VIỆC',col(1)|curses.A_BOLD)
   available=max(0,h-16)
   if selected<offset:offset=selected
   if selected>=offset+max(1,available):offset=max(0,selected-max(1,available)+1)
   labels={'starting':'KHỞI TẠO','running':'ĐANG CHẠY','completed':'HOÀN TẤT','failed':'LỖI','blocked':'BỊ KẸT','interrupted':'GIÁN ĐOẠN','external':'BẢN GHI','superseded':'ĐÃ THAY THẾ'}
   for i,row in enumerate(rows[offset:offset+available],offset):
    id,name,state,updated,detail,log=row
    mark='◐◓◑◒'[int(tick*4)%4] if state in ('starting','running') else '●'
    colorid=2 if state in ('running','completed') else 4 if state in ('failed','interrupted') else 0 if state=='superseded' else 3
    put(8+i-offset,2,f'{mark} {labels.get(state,state):10}  {name}  [{id}]',col(colorid)|(curses.A_REVERSE if i==selected else 0))
   if not rows:put(8,2,'Không có job phù hợp.' if query else ('Không còn việc cần xử lý. Nhấn a để xem lịch sử.' if all_rows else 'Chưa có job nào được đăng ký.'))
   if rows and h>=15:
    id,name,state,updated,detail,log=rows[selected];snap=progress_snapshot(log)
    if state=='external' and neo[id]['pct'] is not None:snap={'progress_pct':neo[id]['pct']}
    y=max(9,h-7);put(y,1,'CHI TIẾT',col(1)|curses.A_BOLD)
    pct=snap.get('progress_pct');valid=isinstance(pct,(int,float)) and not isinstance(pct,bool) and 0<=pct<=100
    if valid:
     n=max(5,min(22,w-45));filled=round(pct*n/100)
     bar='█'*filled+'░'*(n-filled)+'  '+f'{pct:g}%'
     if state=='external':bar+='  (bản ghi nguồn ngoài)'
     elif state not in ('running','starting'):bar+='  (số liệu cuối)'
    else:bar='░'*max(5,min(22,w-45))+'  chưa có số liệu'
    put(y+1,2,bar,col(5))
    retry=snap.get('retry_count');peer=snap.get('peers')
    fields=['Retry: '+(str(retry) if isinstance(retry,int) and not isinstance(retry,bool) and retry>=0 else '—')]
    if isinstance(peer,int) and not isinstance(peer,bool) and peer>=0:fields.append('Peer: '+str(peer))
    owner='Nguồn ngoài (bản ghi)' if state=='external' else ('Chưa phân công / ghi tay' if not log else 'Tiến trình cục bộ qua monitor')
    put(y+2,2,'Phụ trách: '+owner+'  ·  '+'  ·  '.join(fields))
    message=(snap.get('message') if state in ('starting','running') else None) or detail or ''
    if show_log and log:
     try:
      with open(log,'rb') as f:
       f.seek(0,os.SEEK_END);size=f.tell();f.seek(max(0,size-4096));tail=f.read().decode('utf-8','replace').splitlines()
      message='Log cuối: '+next((line for line in reversed(tail) if line.strip() and not line.startswith('WORKDAY_PROGRESS ')),'Chưa có log')
     except OSError:message='Không đọc được log.'
    put(y+3,2,''.join(ch if ch.isprintable() else ' ' for ch in str(message)))
    put(y+4,2,('Nguồn: '+updated if state=='external' else 'Cập nhật: '+updated),curses.A_DIM)
   put(h-1,1,'0–6 lọc  n cần xử lý  / tìm  ↑↓ chọn  h thay đổi  v chi tiết  l log  q thoát' + (' · lỗi đọc nguồn ngoài' if neo_error else ''),curses.A_DIM)
   if panel and rows:
    import textwrap
    job_id,name,state,updated,detail,log=rows[selected]
    content=event_lines(c,job_id) if panel=='history' else [name,'Mã: '+job_id,'Trạng thái: '+state,'Cập nhật: '+updated,detail or '', 'Log: '+str(log or 'Không có')]
    wrapped=[]
    for line in content:wrapped.extend(textwrap.wrap(line,max(12,w-5)) or [''])
    panel_offset=min(panel_offset,max(0,len(wrapped)-max(1,h-5)))
    screen.erase();put(0,1,('THAY ĐỔI: ' if panel=='history' else 'CHI TIẾT: ')+name,col(1)|curses.A_BOLD)
    put(1,1,'↑↓ / PgUp PgDn cuộn · Esc quay lại · UTC+7 · Mới nhất trước',curses.A_DIM)
    for j,line in enumerate(wrapped[panel_offset:panel_offset+max(1,h-5)]):put(j+3,1,line)
    put(h-1,1,f'{panel_offset+1}/{len(wrapped)} dòng · Lịch sử chỉ bắt đầu khi monitor ghi nhận',curses.A_DIM)
   screen.refresh()
   try:key=screen.get_wch()
   except curses.error:continue
   if panel:
    if key in ('q','\x1b','h','v'):panel=None;panel_offset=0
    elif key in (curses.KEY_DOWN,'j'):panel_offset+=1
    elif key in (curses.KEY_UP,'k'):panel_offset=max(0,panel_offset-1)
    elif key==curses.KEY_NPAGE:panel_offset+=max(1,h-5)
    elif key==curses.KEY_PPAGE:panel_offset=max(0,panel_offset-max(1,h-5))
    continue
   if searching:
    if key in ('\n','\r',curses.KEY_ENTER):searching=False
    elif key=='\x1b':searching=False;query=''
    elif key in ('\b','\x7f',curses.KEY_BACKSPACE):query=query[:-1]
    elif isinstance(key,str) and key.isprintable() and len(query)<80:query+=key
    selected=0;offset=0
    continue
   if key in ('q','Q','\x1b'):break
   if key in FILTERS:filter_key=key;selected=0;offset=0;continue
   if key=='a':filter_key='0' if filter_key!='0' else 'n';selected=0;offset=0;continue
   if key in ('h','v') and rows:panel='history' if key=='h' else 'detail';panel_offset=0;continue
   if key=='/':searching=True;continue
   if key=='l':show_log=not show_log;continue
   if key=='r':last_refresh=0;continue
   if key in (curses.KEY_DOWN,'j'):selected=min(max(0,len(rows)-1),selected+1)
   if key in (curses.KEY_UP,'k'):selected=max(0,selected-1)
 try:curses.wrapper(run)
 except KeyboardInterrupt:pass

def worker(c,id):
 row=c.execute('SELECT command,log_path FROM jobs WHERE id=?',(id,)).fetchone()
 if not row:return 2
 cmd=json.loads(row[0]);update(c,id,state='running',pid=os.getpid(),detail='Tiến trình đang chạy; xem log để biết bước hiện tại.')
 try:
  with open(row[1],'ab',buffering=0) as log:
   log.write(('['+now()+'] Bắt đầu\n').encode());p=subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL)
   log.write(('\n['+now()+'] Mã thoát: '+str(p.returncode)+'\n').encode())
  update(c,id,state='completed' if p.returncode==0 else 'failed',exit_code=p.returncode,detail='Lệnh hoàn tất; mã thoát 0 không thay thế việc kiểm tra kết quả.' if p.returncode==0 else 'Lệnh kết thúc có lỗi; xem log.')
  return 0
 except Exception as e:
  update(c,id,state='failed',detail='Không thể chạy lệnh: '+type(e).__name__);return 1

def main():
 if len(sys.argv)==2 and sys.argv[1] in ('--version','-v','-V'):print(VERSION);return 0
 a=argparse.ArgumentParser(description='Theo dõi các job được chạy qua công cụ này.')
 sub=a.add_subparsers(dest='action');sub.add_parser('status',help='Hiện trạng thái các job')
 w=sub.add_parser('watch',help='Cập nhật trạng thái định kỳ');w.add_argument('--interval',type=int,default=1)
 hi=sub.add_parser('history',help='Xem các thay đổi đã ghi nhận, thời gian UTC+7');hi.add_argument('id')
 s=sub.add_parser('show',help='Hiện chi tiết một job');s.add_argument('id')
 lg=sub.add_parser('log',help='Xem log job');lg.add_argument('id');lg.add_argument('--follow',action='store_true')
 st=sub.add_parser('start',help='Chạy lệnh trong nền và lưu log');st.add_argument('--name',required=True);st.add_argument('command',nargs=argparse.REMAINDER)
 rec=sub.add_parser('record',help='Đăng ký task thủ công; không tự chạy agent');rec.add_argument('--id',required=True);rec.add_argument('--name',required=True);rec.add_argument('--reason',required=True)
 tr=sub.add_parser('transition',help='Đổi trạng thái task thủ công và ghi lý do');tr.add_argument('id');tr.add_argument('--state',required=True,choices=['running','blocked','failed','completed','superseded']);tr.add_argument('--reason',required=True);tr.add_argument('--evidence',default='')
 wr=sub.add_parser('_worker',help=argparse.SUPPRESS);wr.add_argument('id')
 args=a.parse_args();c=connect()
 if args.action=='record':
  if not args.id.strip() or not args.name.strip() or not args.reason.strip():print('error: id/name/reason must be non-empty');return 2
  if c.execute('SELECT 1 FROM jobs WHERE id=?',(args.id,)).fetchone():print('error: ID exists; use transition <id> --state <state> --reason <reason>');return 1
  t=now();c.execute('INSERT INTO jobs VALUES (?,?,?,?,?,?,?,?,?,?)',(args.id,args.name,'running',t,t,None,None,None,None,args.reason));c.commit();publish(c);print('id: '+encode(args.id));print('state: running');return 0
 if args.action=='transition':
  r=c.execute('SELECT command,state FROM jobs WHERE id=?',(args.id,)).fetchone()
  if not r:print('error: Unknown job ID');return 1
  if r[0] is not None:print('error: Managed worker tasks update automatically; manual transition refused');return 1
  if not args.reason.strip():print('error: --reason must be non-empty');return 2
  if args.state=='completed' and not args.evidence.strip():print('error: completed requires --evidence describing verified results');return 2
  detail=args.reason+(' | Bằng chứng: '+args.evidence if args.evidence.strip() else '')
  update(c,args.id,state=args.state,detail=detail);print('id: '+encode(args.id));print('state: '+encode(args.state));return 0
 if args.action in (None,'status'):show(c);return 0
 if args.action=='watch':
  try:import curses
  except ImportError:
   show(c);print('help: Interactive view needs curses; use status/show/history, or install windows-curses on Windows.');return 0
  if args.interval<1:print('error: interval phải từ 1 giây');return 2
  if sys.stdin.isatty() and sys.stdout.isatty():interactive(c,args.interval);return 0
  show(c);return 0
 if args.action=='history':
  if not c.execute('SELECT 1 FROM jobs WHERE id=?',(args.id,)).fetchone():print('error: Không tìm thấy job '+encode(args.id));return 1
  print('job: '+encode(args.id))
  print('timezone: UTC+7')
  print('history: '+encode(event_lines(c,args.id)))
  return 0
 if args.action=='show':
  reconcile(c);r=c.execute('SELECT id,name,state,created,updated,pid,exit_code,log_path,detail FROM jobs WHERE id=?',(args.id,)).fetchone()
  if not r:print('error: Không tìm thấy job '+encode(args.id));return 1
  for k,v in zip(('id','name','state','created','updated','pid','exit_code','log','detail'),r):print(k+': '+encode(v))
  return 0
 if args.action=='log':
  r=c.execute('SELECT log_path FROM jobs WHERE id=?',(args.id,)).fetchone()
  if not r or not r[0]:print('error: Không có log cho job này');return 1
  position=0
  try:
   while True:
    if Path(r[0]).exists():
     with open(r[0],encoding='utf-8',errors='replace') as f:
      f.seek(position);sys.stdout.write(f.read());position=f.tell();sys.stdout.flush()
    if not args.follow:return 0
    reconcile(c);state=c.execute('SELECT state FROM jobs WHERE id=?',(args.id,)).fetchone()[0]
    if state not in ('starting','running'):return 0
    time.sleep(1)
  except KeyboardInterrupt:return 0
 if args.action=='start':
  cmd=args.command[1:] if args.command and args.command[0]=='--' else args.command
  if not cmd:print('error: Cần lệnh sau --');return 2
  id=uuid.uuid4().hex[:10];log=BASE/(id+'.log');t=now();c.execute('INSERT INTO jobs VALUES (?,?,?,?,?,?,?,?,?,?)',(id,args.name,'starting',t,t,None,None,json.dumps(cmd),str(log),'Đang khởi tạo'));c.commit();publish(c)
  try:subprocess.Popen([sys.executable,str(Path(__file__).resolve()),'_worker',id],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)
  except Exception as e:update(c,id,state='failed',detail='Không khởi tạo được worker: '+type(e).__name__);print('error: Không khởi tạo được worker');return 1
  print('id: '+encode(id));print('state: starting');print('log: '+encode(str(log)));return 0
 if args.action=='_worker':return worker(c,args.id)
 return 2
if __name__=='__main__':sys.exit(main())
