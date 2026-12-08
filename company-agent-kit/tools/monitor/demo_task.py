import json,time,argparse
p=argparse.ArgumentParser();p.add_argument('--fail',action='store_true');a=p.parse_args()
for pct in (0,50,100):
 print('WORKDAY_PROGRESS '+json.dumps({'progress_pct':pct,'message':'Demo checkpoint '+str(pct)}),flush=True);time.sleep(0.2)
if a.fail:raise SystemExit(7)
print('DEMO_OK',flush=True)
