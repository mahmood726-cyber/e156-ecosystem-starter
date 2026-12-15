import csv,glob,json
rows=list(csv.DictReader(open(glob.glob('chat_files/*/*.csv')[0])))
with open('work/inputs.csv','w') as f:
 w=csv.writer(f);w.writerow(list(rows[0])+['trial','source'])
 for r in rows:
  i=int(r['row']);w.writerow(list(r.values())+[['VICTORIA','VICTOR','SOCRATES-REDUCED'][min(i-1,2)],'Review pp 1114-15' if 'printed' in r['scenario'] else 'Phase 3 reports and pooled Table 2'])
 for key,values in [('Figure 5 rows as printed',[(691,747),(348,362),(14,16),(16,16),(10,16),(10,16)]),('HF admission phase 3 only',[(691,747),(348,362)]),('First CV death phase 3 only',[(206,225),(201,222)])]:
  for i,(a,b) in enumerate(values):
   n,k=[(2526,2524),(3053,3052),(91,92)][min(i,2)]
   w.writerow([key,i+1,a,n,b,k,['VICTORIA','VICTOR','SOCRATES-REDUCED'][min(i,2)],'Fig 5 p1115' if 'printed' in key else 'Fig 4 and pooled Table 2' if 'First' in key else 'Fig 5 and pooled Table 2'])
with open('work/extraction.csv','w') as f:
 w=csv.writer(f);w.writerow(['scenario','figure_row','trial','source','arm','events','denominator','verification_status','original_location','time_window','reviewer_1','reviewer_2','resolution'])
 for r in csv.DictReader(open('work/inputs.csv')):
  for arm,z in [('vericiguat','t'),('placebo','c')]:
   w.writerow([r['scenario'],r['row'],r['trial'],r['source'],arm,r['events_'+z],r['total_'+z],'pending human verification','','','','',''])
