from PIL import Image,ImageDraw,ImageFont
import math,json
im=Image.new("RGB",(1500,1180),'#fffef9');d=ImageDraw.Draw(im)
ink='#182626';green='#105f5c';gray='#48615e';gold='#ffda52'
def t(x,y,s,n=29,c=ink,style='',a='la'):
 f=ImageFont.truetype('/usr/share/fonts/truetype/'+('artifacts/playfair-display/PlayfairDisplay_700Bold.ttf' if style=='serif' else 'dejavu/DejaVuSans'+style+'.ttf'),n)
 d.text((x,y),s,font=f,fill=c,anchor=a)
def line(y,w=1):d.line((80,y,1420,y),fill=ink,width=w)
line(35,6);t(80,57,'SYNTHESIS    /    RECONSTRUCTION  01',23,green,'-Bold');t(1420,57,'VERICIGUAT     •     RESEARCH PREVIEW',23,gray,'-Bold','ra')
t(74,95,'Which deaths count?',94,ink,'serif')
t(80,250,'Across two trials, 854 cardiovascular deaths counted as the first event.',35)
t(80,299,'Including deaths after a heart failure admission brings the total to 1,493.',35)
for x,s,c in [(80,'First event',green),(500,'After an earlier admission',gold)]:
 d.rectangle((x,400,x+28,428),fill=c);t(x+43,396,s,27)
for y,name,a,b in [(470,'Vericiguat',407,299),(560,'Placebo',447,340)]:
 t(80,y+9,name,31,ink,'-Bold')
 pos=lambda v:340+v*1.19
 for l,r,c,k in [(0,a,green,'white'),(a,a+b,gold,ink)]:
  d.rectangle((pos(l),y,pos(r),y+62),fill=c);t(pos((l+r)/2),y+10,str(r-l),30,k,'-Bold','ma')
 t(1420,y+8,str(a+b),32,ink,'-Bold','ra')
line(676);t(80,703,'Same two trials, different precision',47,ink,'serif')
t(1420,732,'Risk ratio (95% CI)',24,gray,'-Bold','ra')
r=json.load(open('work/results.json'));v=r['CV death phase 3 only']
for i,(s,z) in enumerate([('First-event deaths',r['First CV death phase 3 only']['random']),('All CV deaths',v['random']),('All CV deaths · modified HK',v['modifiedHK'])]):
 y=834+73*i;t(80,y-19,s,28)
 X=lambda v:798+259*math.log2(v)
 d.line((798,y-37,798,y+37),fill='#9a9f99',width=2)
 d.line((X(z[1]),y,X(z[2]),y),fill=green,width=5);x=X(z[0]);d.polygon([(x-12,y),(x,y-12),(x+12,y),(x,y+12)],fill=green)
 t(1420,y-19,'%.3f (%.3f–%.3f)'%tuple(z),28,ink,'','ra')
t(798,1012,'1 · no difference',22,gray,'','ma')
line(1064);t(80,1084,'Source: Zannad et al., Table 2. Independent random-effects risk ratios. HK = Hartung–Knapp.',24,gray)
t(80,1121,'Crude risks ignore censoring. The additional 639 deaths reflect endpoint definitions, not treatment effect.',23,gray)
im.save('Vericiguat_01.png')
