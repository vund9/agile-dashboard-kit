import copy,json,unittest
from pathlib import Path
from morning_brief import build
BASE=json.loads((Path(__file__).resolve().parents[1]/'fixtures/day-input.json').read_text())
class BriefTest(unittest.TestCase):
 def test_partial_and_counts(self):
  r=build(BASE);self.assertEqual(r['coverage'],'partial');self.assertEqual(r['meeting_counts']['scheduled'],4);self.assertEqual(r['meeting_counts']['conduct_confirmed'],2);self.assertEqual(r['meeting_counts']['conduct_remaining'],2);self.assertEqual(r['meeting_counts']['role_unknown'],1);self.assertEqual(r['meeting_counts']['ended'],1)
 def test_dedupe_provenance(self):
  r=build(BASE);m=next(x for x in r['meetings'] if x['canonical_id']=='DAILY-25');self.assertEqual(len(m['source_evidence']),2)
 def test_calendar_boundaries(self):
  r=build(BASE);ids={x['id'] for x in r['meetings']};self.assertNotIn('M-CANCEL',ids);self.assertNotIn('M-TOMORROW',ids);self.assertNotIn('M-ALLDAY',ids);self.assertIn('M-NIGHT',ids);self.assertEqual(r['meeting_counts']['all_day_items'],1)
 def test_overlap(self):self.assertEqual(len(build(BASE)['overlaps']),1)
 def test_snapshot_not_forecast(self):
  p=build(BASE)['projects'][0];self.assertEqual(p['source_status'],'stale');self.assertEqual(p['done_in_snapshot'],1);self.assertEqual(p['tasks_in_snapshot'],4);self.assertEqual(p['milestone_conclusion'],'not_assessed');self.assertEqual(p['overdue_ids'],['T-01'])
 def test_candidates_not_scheduled(self):
  a=copy.deepcopy(BASE);a['appointment_candidates']*=3;self.assertEqual(build(a)['meeting_counts']['scheduled'],4)
 def test_tentative_host_separate(self):
  a=copy.deepcopy(BASE)
  for m in a['meetings']:
   if m['canonical_id']=='DAILY-25':m['status']='tentative'
  r=build(a);self.assertEqual(r['meeting_counts']['tentative'],1);self.assertEqual(r['meeting_counts']['conduct_confirmed'],1)
 def test_newer_cancellation_wins(self):
  a=copy.deepcopy(BASE);m=copy.deepcopy(a['meetings'][0]);m['id']='new-cancel';m['status']='cancelled';m['updated_at']='2026-11-25T07:00:00+07:00';a['meetings'].append(m);self.assertEqual(build(a)['meeting_counts']['scheduled'],3)
 def test_timezone_equivalent_occurrence_dedupes(self):
  a=copy.deepcopy(BASE);a['meetings'][1]['occurrence_start']='2026-11-25T02:00:00Z';self.assertEqual(build(a)['meeting_counts']['scheduled'],4)
 def test_same_title_different_identity_not_deduped(self):
  a=copy.deepcopy(BASE);m=copy.deepcopy(a['meetings'][0]);m['id']='another';m['canonical_id']='other-series';a['meetings'].append(m);self.assertEqual(build(a)['meeting_counts']['scheduled'],5)
 def test_ambiguous_duplicate_rejected(self):
  a=copy.deepcopy(BASE);a['meetings'][1]['user_role']='attendee'
  with self.assertRaises(ValueError):build(a)
 def test_naive_timestamp_rejected(self):
  a=copy.deepcopy(BASE);a['as_of']='2026-11-25T08:00:00'
  with self.assertRaises(ValueError):build(a)
 def test_future_source_cutoff_rejected(self):
  a=copy.deepcopy(BASE);a['sources'][0]['data_as_of']='2026-11-26T07:00:00+07:00'
  with self.assertRaises(ValueError):build(a)
 def test_fresh_requires_cutoffs(self):
  a=copy.deepcopy(BASE);a['sources'][0]['data_as_of']=None
  with self.assertRaises(ValueError):build(a)
 def test_fresh_mapped_agenda_remains_proposed(self):
  a=copy.deepcopy(BASE);a['sources'][3]['status']='fresh';a['sources'][3]['data_as_of']='2026-11-25T07:50:00+07:00';r=build(a);m=next(x for x in r['meetings'] if x['id']=='M-01');self.assertEqual(m['agenda_confirmed'],[]);self.assertTrue(m['agenda_proposed']);self.assertEqual(m['prep_status'],'draft')
 def test_old_data_cannot_claim_fresh(self):
  a=copy.deepcopy(BASE);a['sources'][3]['status']='fresh';self.assertEqual(build(a)['projects'][0]['source_status'],'stale')
 def test_no_calendar_sources_not_complete(self):
  a=copy.deepcopy(BASE);a['sources']=[s for s in a['sources'] if s['kind']!='calendar']
  with self.assertRaises(ValueError):build(a)
 def test_cutoff_after_fetch_rejected(self):
  a=copy.deepcopy(BASE);a['sources'][0]['data_as_of']='2026-11-25T07:59:00+07:00'
  with self.assertRaises(ValueError):build(a)
 def test_determinism_no_input_mutation(self):
  a=copy.deepcopy(BASE);r1=build(a);r2=build(a);self.assertEqual(a,BASE);self.assertEqual(r1,r2)
if __name__=='__main__':unittest.main()
