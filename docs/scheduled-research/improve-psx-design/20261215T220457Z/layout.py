from lxml import html
from pathlib import Path
from PIL import ImageFont
import csv, json, re
doc=html.fromstring(Path('index.html').read_bytes().decode())
ids=doc.xpath('//@id')
assert len(set(ids))==len(ids)
for a in doc.xpath('//a/@href'):
 assert (a.startswith('#') and a[1:] in ids) or a.startswith('https://'),a
assert not doc.xpath('//script[@src]|//iframe|//img')
raw=doc.xpath('//script/text()')[0];d=json.loads(raw.split('const data=')[1].split(',files=')[0])
noscript=doc.xpath('//noscript')[0].text_content()
r=json.load(open('../work/results.json'))
for k,m in [('First CV death phase 3 only','random'),('CV death phase 3 only','random'),('CV death phase 3 only','modifiedHK')]:
 v=r[k][m];assert '%.3f (%.3f–%.3f)'%tuple(v) in noscript
for i,row in enumerate(doc.xpath('//div[@class="traceLine"]')):
 x,y=map(int,row.xpath('mark/text()')[0].split(' + '));n=int(row.xpath('b/text()')[0].replace(',',''));assert x+y==n
 data=d[['First CV death phase 3 only','CV death phase 3 only'][i]]
 assert x==sum(z[0] for z in data) and y==sum(z[2] for z in data)
print(len(ids),'unique IDs. Hash targets, fallback intervals and two headline sums OK')
def width(s,size,bold=False):
 return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',size).getlength(s)
style=doc.xpath('//style/text()')[0];assert 'grid-template-columns:auto minmax(15px,1fr) 78px auto' in style
for viewport in (320,360,390,600,601,720,721,768,1024,1280,1440):
 body=min(viewport,1080)-.08*viewport
 available=body if viewport<=720 else body*.475
 required=width('999',14)+10+width('/ 3053',14)+ (15+78+(12 if viewport<=360 else 24) if viewport<=600 else width('Vericiguat',14)+12+72+32)
 trace=width('706 + 787',16,True)+10+18+width('1,493',26,True)+24 if viewport<=600 else width('706 + 787',14,True)+10+16+14*4.5+42+width('All cardiovascular deaths',14)
 assert available>required and body>trace,(viewport,available,required,body,trace)
 print(viewport,'Estimated field / headline clearance in px',int(available-required),int(body-trace))
