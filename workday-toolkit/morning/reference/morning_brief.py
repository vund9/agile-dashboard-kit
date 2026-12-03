#!/usr/bin/env python3
"""Deterministic offline reference: synthetic/local JSON in, evidence-linked brief out."""
import argparse,copy,datetime,json,sys
from pathlib import Path
TZ=datetime.timezone(datetime.timedelta(hours=7))
VALID_ROLES={'host','facilitator','attendee','unknown'}
def dt(value):
 x=datetime.datetime.fromisoformat(value.replace('Z','+00:00'))
 if x.tzinfo is None:raise ValueError('Timestamp must include timezone offset')
 return x

def build(data):
 if data.get('schema_version')!='0.1':raise ValueError('Unsupported schema_version')
 if data.get('timezone')!='Asia/Ho_Chi_Minh':raise ValueError('Reference supports Asia/Ho_Chi_Minh only')
 now=dt(data['as_of']).astimezone(TZ);day=now.replace(hour=0,minute=0,second=0,microsecond=0);end=day+datetime.timedelta(days=1)
 sources={x['id']:copy.deepcopy(x) for x in data['sources']}
 if len(sources)!=len(data['sources']):raise ValueError('Duplicate source IDs')
 if not any(x['kind']=='calendar' for x in sources.values()):raise ValueError('No calendar sources declared; cannot claim complete coverage')
 health=[]
 for source in sources.values():
  status=source['status']
  if status not in {'fresh','stale','unavailable','partial'}:raise ValueError('Invalid source status')
  for key in ('fetched_at','data_as_of'):
   if source.get(key) and dt(source[key])>now:raise ValueError('Source timestamp lies after as_of')
  if status=='fresh' and not (source.get('fetched_at') and source.get('data_as_of')):raise ValueError('Fresh source needs two timestamps')
  if source.get('fetched_at') and source.get('data_as_of') and dt(source['data_as_of'])>dt(source['fetched_at']):raise ValueError('data_as_of cannot follow fetched_at')
  threshold=source.get('freshness_max_age_minutes')
  if not isinstance(threshold,(int,float)) or isinstance(threshold,bool) or threshold<=0:raise ValueError('Positive freshness threshold required')
  if status=='fresh' and (now-dt(source['data_as_of'])).total_seconds()>threshold*60:
   status='stale';source['status']='stale'
  health.append({'source_id':source['id'],'status':status,'fetched_at':source.get('fetched_at'),'data_as_of':source.get('data_as_of'),'evidence_id':source['id']})
 calendar_incomplete=any(x['kind']=='calendar' and x['status']!='fresh' for x in sources.values())
 unique={}
 for original in data['meetings']:
  x=copy.deepcopy(original)
  if x['source_id'] not in sources:raise ValueError('Unknown meeting source')
  if sources[x['source_id']]['kind']!='calendar':raise ValueError('Meeting source must be calendar')
  if sources[x['source_id']]['status']=='unavailable':raise ValueError('Unavailable source cannot supply meetings as current snapshot')
  if not x.get('evidence_id'):raise ValueError('Meeting missing evidence_id')
  start,finish=dt(x['start']),dt(x['end'])
  if finish<=start:raise ValueError('Meeting end must follow start')
  if x['user_role'] not in VALID_ROLES:raise ValueError('Unknown meeting role enum')
  if x['status'] not in {'confirmed','tentative','cancelled'}:raise ValueError('Unknown meeting status')
  # Stable calendar identity must be supplied by adapter, never inferred from title.
  key=(x.get('canonical_id') or x['source_id']+':'+x['id'],dt(x['occurrence_start']).astimezone(datetime.timezone.utc).isoformat())
  x['source_evidence']=[{'source_id':x['source_id'],'evidence_id':x['evidence_id']}]
  if key in unique:
   old=unique[key];merged=old['source_evidence']+x['source_evidence']
   a,b=dt(old['updated_at']),dt(x['updated_at'])
   if a==b and any(old[k]!=x[k] for k in ('start','end','status','user_role','project_id','all_day')):raise ValueError('Conflicting equal-revision meeting records')
   if b>a:unique[key]=x
   unique[key]['source_evidence']=merged
  else:unique[key]=x
 meetings=[];all_day=[]
 projects={p['id']:p for p in data['projects']}
 if len(projects)!=len(data['projects']):raise ValueError('Duplicate project IDs')
 for x in unique.values():
  if x['status']=='cancelled' or not(dt(x['start'])<end and dt(x['end'])>day):continue
  project_id=x.get('project_id')
  if project_id and project_id not in projects:raise ValueError('Unknown project link; leave null if unmapped')
  if x['all_day']:all_day.append(x);continue
  x['needs_preparation']=x['user_role'] in {'host','facilitator'} and x['status']=='confirmed' and dt(x['end'])>now
  x['agenda_proposed']=['Xác nhận tiến độ và số liệu còn thiếu','Gỡ blocker và chốt người phụ trách','Chốt quyết định, hạn và bước theo dõi'] if project_id else ['Xác nhận mục tiêu và người cần quyết định']
  x['prep_evidence']=[t['evidence_id'] for t in data['tasks'] if t['project_id']==project_id and t['state'] in {'blocked','review'}]
  x['project_data_status']=sources[projects[project_id]['source_id']]['status'] if project_id else 'unmapped'
  x['prep_status']='incomplete' if x['project_data_status']!='fresh' or x['user_role']=='unknown' else 'draft'
  x['timing']='ended' if dt(x['end'])<=now else ('ongoing' if dt(x['start'])<=now else 'upcoming')
  meetings.append(x)
 meetings.sort(key=lambda x:(dt(x['start']),x['id']))
 overlaps=[]
 for i,a in enumerate(meetings):
  for b in meetings[i+1:]:
   if dt(a['start'])<dt(b['end']) and dt(b['start'])<dt(a['end']):overlaps.append({'meeting_ids':[a['id'],b['id']],'evidence_ids':[a['evidence_id'],b['evidence_id']]})
 summary=[];priorities=[]
 for p in data['projects']:
  source=sources[p['source_id']];ts=[t for t in data['tasks'] if t['project_id']==p['id']]
  for t in ts:
   if t['state'] not in {'todo','running','blocked','review','done'}:raise ValueError('Invalid task state')
   if not t.get('evidence_id'):raise ValueError('Task missing evidence')
  blocked=[t['id'] for t in ts if t['state']=='blocked']
  overdue=[t['id'] for t in ts if t['state']!='done' and datetime.date.fromisoformat(t['due'])<now.date()]
  summary.append({'project_id':p['id'],'name':p['name'],'tasks_in_snapshot':len(ts),'done_in_snapshot':sum(t['state']=='done' for t in ts),'blocked_ids':blocked,'overdue_ids':overdue,'source_status':source['status'],'data_as_of':source.get('data_as_of'),'milestone_due':p['milestone_due'],'milestone_conclusion':'not_assessed','reason':'Snapshot counts are not whole-project progress or a forecast.','evidence_ids':[p['evidence_id']]+[t['evidence_id'] for t in ts]})
  if source['status']!='fresh':priorities.append({'action':'Cập nhật nguồn tiến độ '+p['name']+' trước khi báo cáo như dữ liệu hôm nay.','evidence_ids':[source['id'],p['evidence_id']]})
  for t in ts:
   if t['state']=='blocked':priorities.append({'action':'Xác nhận/gỡ blocker '+t['id']+' với '+t['owner']+'; số liệu theo snapshot, chưa coi là trạng thái live.','evidence_ids':[t['evidence_id']]})
 unknown=[x['id'] for x in meetings if x['user_role']=='unknown']
 return {'schema_version':'0.1','synthetic':bool(data.get('synthetic',False)),'as_of':data['as_of'],'timezone':data['timezone'],'coverage':'partial' if calendar_incomplete else 'complete_for_configured_sources','source_health':health,'meeting_counts':{'scheduled':len(meetings),'confirmed':sum(x['status']=='confirmed' for x in meetings),'tentative':sum(x['status']=='tentative' for x in meetings),'ended':sum(x['timing']=='ended' for x in meetings),'upcoming_or_ongoing':sum(x['timing']!='ended' for x in meetings),'conduct_confirmed':sum(x['user_role'] in {'host','facilitator'} and x['status']=='confirmed' for x in meetings),'conduct_remaining':sum(x['needs_preparation'] for x in meetings),'role_unknown':len(unknown),'all_day_items':len(all_day)},'meetings':meetings,'all_day_items':all_day,'overlaps':overlaps,'projects':summary,'priorities':priorities,'appointment_candidates':data.get('appointment_candidates',[]),'limitations':['Only configured, supplied sources; no live connectors.','Role unknown is not counted as host.','Agenda proposed is not confirmed meeting content.','No calendar or message writes.']}

def main():
 parser=argparse.ArgumentParser(description='Generate an offline reference brief from normalized JSON. No network or provider access.')
 parser.add_argument('input',type=Path);parser.add_argument('--output',type=Path)
 args=parser.parse_args()
 try:
  result=build(json.loads(args.input.read_text(encoding='utf-8')))
  text=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
  if args.output:args.output.write_text(text,encoding='utf-8');print('output: '+json.dumps(str(args.output)));print('coverage: '+result['coverage'])
  else:print(text,end='')
  return 0
 except (ValueError,KeyError,TypeError,OSError) as e:
  print(json.dumps({'error':str(e),'help':'Check spec/DATA-CONTRACT.txt and normalized input; do not infer missing source data.'},ensure_ascii=False));return 1
if __name__=='__main__':sys.exit(main())
