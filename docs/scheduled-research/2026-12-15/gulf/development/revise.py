import csv,json,pathlib
from pathlib import Path
def save(name,rows):
 with open('work/'+name,'w') as f:csv.writer(f,lineterminator='\n').writerows(rows)
r=list(csv.reader(open('orig/inputs.csv')))
eu='https://www.clinicaltrialsregister.eu/ctr-search/trial/2013-002287-11/results'
ids='02861534 05093933 01951625'.split()
for title,i,extra in [('CV death including phase 2',3,[15,364,6,92]),('HF admission including phase 2',7,[57,364,21,92]),('Registry serious adverse events',0,[97,363,30,92])]:
 for j,row in enumerate(([x[2:6] for x in r if x[0]==['','', '', 'CV death phase 3 only','','','','HF admission phase 3 only'][i]] if i else [[852,2519,897,2515],[732,3049,766,3049]])+[extra]):
  r.append([title,j+1,*row,['VICTORIA','VICTOR','SOCRATES-REDUCED'][j],('NCT'+ids[j]+' Results / Serious adverse events / Total') if not i else ('EU 2013-002287-11 clinical events at 16 weeks' if j==2 else 'Phase 3 reports and pooled Table 2')])
save('inputs.csv',r)
e=[next(csv.reader(open('orig/extraction.csv')))]
for s,i,a,n,b,m,t,src in r[1:]:
 printed=s.startswith('Figure');sae=s.startswith('Registry')
 url='https://annalsmem.com/files/articles/pdf/3231/show#page='+('8' if s[7] in '34' else '9') if printed else ('https://clinicaltrials.gov/study/NCT'+ids[int(i)-1]+'?tab=results' if sae else ['https://doi.org/10.1056/NEJMoa1915928','https://pubmed.ncbi.nlm.nih.gov/40897189/',eu][int(i)-1])
 for arm,x,y in [('vericiguat',a,n),('placebo',b,m)]:e.append([s,i,t,src,arm,x,y,'pending human verification',url,'as plotted' if printed else 'registry AE window, reconcile' if sae else '16 weeks' if int(i)==3 else 'trial follow-up','','',''])
save('extraction.csv',e)
ct='07901270 05704478 07877831 06601465 07047547 06812546 06697353 02861534 04722562 04722484 06671990 05420012 07444398 01951638 01951625 05086952 05658458 07668739 05093933 06632483 05714085 07697833 05666518 06486844 06363110 06148935 07697365 06195930 06717204 06474208 07405944 05728502 03255512 07472595 03547583 05799638 05974189 06321094'.split()
pm='32222134 40897189 40884032 33079152 29032136 40892609 26547357 38363272 41020754 41166531 40897188 34191395 41848038 34171959 35656822 40556764 33185650 38934967 36633816 41765262 33999486 33039447 36049817 35791083 34432985 39168957 39956649 32216011 42034271 35258101 35299288 40760843 28369340 33030703 33125516 37655679 38450878 33860924 31820546 39182825 41957830 35589087 40885377 39434631 36729286 37503602 37165988 28586537 43011112 41856301'.split()
d=dict(zip(ids+['05420012','01951638','03547583','06195930'],['VICTORIA | phase 3','VICTOR | phase 3','SOCRATES-REDUCED | separate sensitivity','Utah | verify clinical endpoints','Preserved EF | exclude','Preserved EF | exclude','Single arm | exclude']))
p=dict(zip(['32222134','40897189','40884032','26547357','41765262'],['VICTORIA','VICTOR','VICTOR secondary','SOCRATES-REDUCED','Utah | confirm linkage']))
save('screening.csv',[['record','source','provisional assessment','reviewer1','reviewer2','resolution']]+[['NCT'+x,'https://clinicaltrials.gov/study/NCT'+x,d.get(x,'Assess design and linked reports'),'','',''] for x in ct]+[['PMID'+x,'https://pubmed.ncbi.nlm.nih.gov/'+x+'/',p.get(x,'Priority triage only'),'','',''] for x in pm]+[['Pooled report','https://doi.org/10.1016/S0140-6736(25)01682-4','Link to both phase 3 trials','','','']])
