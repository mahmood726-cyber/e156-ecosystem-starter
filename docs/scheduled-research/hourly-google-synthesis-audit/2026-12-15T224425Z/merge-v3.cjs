// Merge non-overlapping contiguous v3 chunks; use node merge-v3.cjs chunk1.json chunk2.json ...
// Only aggregate output; no case-level data. SD is across cohort means per draw, not pooled chunk SD.
const fs=require('fs');const inputs=process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')));
if(!inputs.length)throw Error('No chunks');
const results=[];
for(const T of [10,20,30,50,100]){
 const cs=inputs.map(a=>{const x=a.filter(v=>v.T===T);if(x.length!==1)throw Error('Missing or duplicate temperature');return x[0]}).sort((a,b)=>a.start-b.start);
 const M=1000;let N=0,end=cs[0].start;
 const s=Array.from({length:4},()=>Array.from({length:4},()=>Array(M).fill(0))),cert=[0,0,0];
 for(const c of cs){if(c.start!==end||c.end<=c.start||c.M!==M)throw Error('Gap, overlap or draw mismatch');const n=c.end-c.start;N+=n;end=c.end;
  for(let k=0;k<3;k++){if(!Number.isFinite(c.cert_sums[k])||c.cert_sums[k]<0||c.cert_sums[k]>n+1e-9)throw Error('Certainty range');cert[k]+=c.cert_sums[k]}
  for(let m=0;m<4;m++)for(let k=0;k<4;k++){const a=c.sums[m][k],cap=n*(k===3?18:1);if(a.length!==M||a.some(x=>!Number.isInteger(x)||x<0||x>cap))throw Error('Invalid draw sums');for(let j=0;j<M;j++)s[m][k][j]+=a[j]}
 }
 const summary=s.map(ms=>ms.map((a,k)=>{const scale=N*(k===3?18:1),mean=a.reduce((x,y)=>x+y,0)/M/scale,sd=Math.sqrt(a.reduce((x,y)=>x+(y/scale-mean)**2,0)/M);return {mean,sd}}));
 results.push({T,start:cs[0].start,end,N,M,certainty:cert.map(x=>x/N),summary});
}
console.log(JSON.stringify({hold:true,human_confirmed:false,results},null,2));
