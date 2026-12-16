// Independent exploratory fixed-tau (zero) contrast NMA. Source: He et al Table 2, DOI 10.3389/fmed.2026.2008823. Published aggregate inputs are not all source verified.
const rows=[
["Deng","lower","standard",4,24,1,11],
["Chen","upper","lower",1,4,4,5],
["Costello","lower","autologous",18,38,6,35],
["Crothers","combined","placebo",2,6,1,7],
["Gogokhia","lower","placebo",3,9,1,10],
["Fang","lower","standard",9,10,5,10],
["Haifer","oral","placebo",11,15,5,20],
["Moayyedi","lower","placebo",9,38,2,37],
["Rossen","upper","autologous",6,23,8,25],
["Paramsothy","lower","placebo",18,41,8,40],
["Quraishi","upper","lower",2,8,6,12],
["Smith","combined","lower",4,12,4,10]];
const nodes=["placebo","lower","upper","combined","oral","standard","autologous"];
function inverse(a){let n=a.length,b=a.map((r,i)=>[...r,...Array.from({length:n},(_,j)=>+(i===j))]);for(let k=0;k<n;k++){let p=k;for(let i=k+1;i<n;i++)if(Math.abs(b[i][k])>Math.abs(b[p][k]))p=i;[b[k],b[p]]=[b[p],b[k]];let z=b[k][k];if(Math.abs(z)<1e-12)throw Error("singular");b[k]=b[k].map(v=>v/z);for(let i=0;i<n;i++)if(i!==k){let f=b[i][k];b[i]=b[i].map((v,j)=>v-f*b[k][j]);}}return b.map(r=>r.slice(n));}
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function contrast(a,b){return nodes.slice(1).map(n=>+(n===a)-+(n===b));}
function fit(crothers,gogokhia,cc){const A=Array.from({length:6},()=>Array(6).fill(0)),B=Array(6).fill(0),obs=[];let N=0;for(let [id,a,b,e,n,f,m] of rows){if(id==="Crothers"&&crothers){f=0;m=6;}if(id==="Gogokhia"&&gogokhia){f=gogokhia==="partial"?1:0;m=9;}N+=n+m; if(e===0||f===0){e+=cc;f+=cc;n+=2*cc;m+=2*cc;}const y=Math.log((e/n)/(f/m)),v=1/e-1/n+1/f-1/m,w=1/v,x=contrast(a,b);obs.push({id,y,v,x});for(let i=0;i<6;i++){B[i]+=w*x[i]*y;for(let j=0;j<6;j++)A[i][j]+=w*x[i]*x[j];}}const V=inverse(A),beta=V.map(r=>dot(r,B));const pairs={};for(let i=1;i<nodes.length;i++)for(let j=0;j<i;j++){const x=contrast(nodes[i],nodes[j]),y=dot(x,beta),se=Math.sqrt(dot(x,V.map(r=>dot(r,x))));pairs[nodes[i]+"/"+nodes[j]]=[Math.exp(y),Math.exp(y-1.95996398454*se),Math.exp(y+1.95996398454*se)];}return {N,Q:obs.reduce((s,o)=>s+(o.y-dot(o.x,beta))**2/o.v,0),df:obs.length-6,pairs};}
const out={baseline:fit(false,false,.5),crothers:fit(true,false,.5),gogokhiaTotal:fit(false,"total",.5),both:fit(true,"total",.5),partial:fit(false,"partial",.5),bothCC025:fit(true,"total",.25),bothCC1:fit(true,"total",1)};
const expected={"lower/placebo":[2.58,1.43,4.66],"upper/lower":[.36,.16,.80],"oral/placebo":[2.93,1.29,6.65]};
for(const [k,v] of Object.entries(expected))if(v.some((a,i)=>Math.abs(a-out.baseline.pairs[k][i])>.006))throw Error("baseline mismatch "+k);
if(out.baseline.N!==450||Object.keys(out.baseline.pairs).length!==21)throw Error("baseline size");

console.log(JSON.stringify(out,null,2));
