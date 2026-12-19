// Independent calculation, not AllMeta. Node.js: node age-check-v14.mjs
import fs from 'node:fs';
const rows=fs.readFileSync(new URL('./age-fields-v14.csv',import.meta.url),'utf8').trim().split('\n').slice(1).map(l=>{const [e,g,...v]=l.split(',');return [e,g,...v.map(Number)]});
for(let i=0;i<rows.length;i+=3)for(let j=2;j<8;j++)if(rows[i][j]!==rows[i+1][j]+rows[i+2][j])throw Error('age sum mismatch');
for(const [endpoint,age,a,n,c,k,b,m] of rows.filter(r=>['any SAE','death'].includes(r[0])&&r[1]!=='6-12 weeks'))for(const [arm,e,d] of [['R3R',a,n],['R3C',c,k]]){const rr=e*m/(b*d),s=Math.sqrt(1/e-1/d+1/b-1/m);console.log(JSON.stringify({endpoint,age,arm,events:e,total:d,controlEvents:b,controlTotal:m,rr,lo:Math.exp(Math.log(rr)-1.96*s),hi:Math.exp(Math.log(rr)+1.96*s),rd:e/d-b/m}));}
