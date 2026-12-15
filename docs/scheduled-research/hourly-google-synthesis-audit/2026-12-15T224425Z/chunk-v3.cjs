// Independent PrIRN Figure 6 chunk runner, v3. Node 18+. No data bundled.
// node chunk-v3.cjs <pinned data directory> <start> <end> > chunk.json
const fs=require('fs'),path=require('path'),crypto=require('crypto');
function chunk(D,P,start,end,M,temps){
 const K=419, results=[];
 for(const T of temps){
  const sums=Array.from({length:4},()=>Array.from({length:4},()=>Array(M).fill(0))),cert=[0,0,0];
  for(let i=start;i<end;i++){
   let state=(20261215^(Math.imul(T,2654435761))^Math.imul(i+1,2246822519))>>>0;if(!state)state=1;
   function u(){state^=state<<13;state^=state>>>17;state^=state<<5;return ((state>>>0)+0.5)/4294967296}
   function gamma(a,d,c){while(true){let x=Math.sqrt(-2*Math.log(u()))*Math.cos(2*Math.PI*u()),v=1+c*x;if(v<=0)continue;v=v*v*v;let q=u();if(q<1-0.0331*x*x*x*x||Math.log(q)<0.5*x*x+d*(1-v+Math.log(v)))return a<1?d*v*Math.exp(Math.log(u())/a):d*v}}
   let w=Array(K).fill(0);for(const r of D[i])r.forEach((b,j)=>b.forEach(k=>w[k]+=1/(j+1)));let z=w.reduce((a,b)=>a+b);w=w.map(x=>T*x/z+.01);
   const ds=w.map(a=>(a<1?a+1:a)-1/3),cs=ds.map(d=>1/Math.sqrt(9*d)),maps=[new Map(),new Map(),new Map()];
   for(let s=0;s<M;s++){
    let a=-1,b=-1,c=-1,va=-1,vb=-1,vc=-1;
    for(let k=0;k<K;k++){let v=gamma(w[k],ds[k],cs[k]);if(v>va){c=b;vc=vb;b=a;vb=va;a=k;va=v}else if(v>vb){c=b;vc=vb;b=k;vb=v}else if(v>vc){c=k;vc=v}}
    const q=[a,b,c];for(let k=1;k<=3;k++){let key=q.slice(0,k).sort((x,y)=>x-y).join(',');maps[k-1].set(key,(maps[k-1].get(key)||0)+1)}
    for(let m=0;m<4;m++){let p=P[m][i-start],o1=+(p[0]===a),o2=q.slice(0,2).filter(x=>p.slice(0,2).includes(x)).length,o3=q.filter(x=>p.includes(x)).length;sums[m][0][s]+=+p.includes(a);sums[m][1][s]+=+(o2===2);sums[m][2][s]+=+(o3===3);sums[m][3][s]+=6*o1+3*o2+2*o3}
   }for(let k=0;k<3;k++)cert[k]+=Math.max(...maps[k].values())/M;
  }
  const N=end-start,summary=sums.map(ms=>ms.map((a,j)=>{let scale=N*(j===3?18:1),mean=a.reduce((x,y)=>x+y,0)/M/scale,sd=Math.sqrt(a.reduce((x,y)=>x+(y/scale-mean)**2,0)/M);return [mean,sd]}));
  results.push({T,start,end,M,cert_sums:cert,summary,sums})
 }
 return results
}
const dir=process.argv[2],start=Number(process.argv[3]),end=Number(process.argv[4]);
function get(n,h){const b=fs.readFileSync(path.join(dir,n));if(crypto.createHash('sha1').update('blob '+b.length+'\\0'.replace('\\0','\0')).update(b).digest('hex')!==h)throw Error('source drift '+n);return b.toString('utf8')}
const D=JSON.parse(get('dermatology_selectors.json','c0b43da95f85561b7059c55b4c439aa027b663d0'));if(!Number.isInteger(start)||!Number.isInteger(end)||start<0||end<=start||end>D.length)throw Error('bad chunk');
const P=["53cbfcdc07d16d8e98cd9fb8bcd2c9c653f8bfc0","be6418bcbb0033571571c3a208f88e32171ab49f","44257f6d483d51014c5dffdb2efc465fba0f34b3","57dfb51f775a779af90ebd40e1ae020df6209081"].map((h,m)=>{const rows=get('dermatology_predictions'+m+'.txt',h).trim().split(/\r?\n/);if(rows.length!==D.length)throw Error('rows');return rows.slice(start,end).map(l=>{let x=l.trim().split(/\s+/).map(Number);if(x.length!==419||x.some(v=>!Number.isFinite(v)||v<0))throw Error('shape');return x.map((_,i)=>i).sort((a,b)=>x[b]-x[a]||a-b).slice(0,3)})});
console.log(JSON.stringify(chunk(D,P,start,end,1000,[10,20,30,50,100])));
