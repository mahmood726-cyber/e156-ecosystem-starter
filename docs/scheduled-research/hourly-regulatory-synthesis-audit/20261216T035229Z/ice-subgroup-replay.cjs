// Independent calculation; no AllMeta execution. Node.js, no dependencies.
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const rows=fs.readFileSync(path.join(__dirname,'ice-subgroups.csv'),'utf8').trim().split('\n').slice(1).map(s=>s.split(','));
function C(n,k){if(k<0||k>n)return 0;let z=1;for(let i=1;i<=Math.min(k,n-k);i++)z=z*(n-i+1)/i;return z}
function fisher(a,n,b,m){const s=a+b,d=C(n+m,s),pr=x=>C(n,x)*C(m,s-x)/d,o=pr(a);let p=0;for(let x=Math.max(0,s-m);x<=Math.min(n,s);x++)if(pr(x)<=o*(1+1e-10))p+=pr(x);return p}
for(const [source,phase,subgroup,A,N,B,M,printed] of rows){const [a,n,b,m]=[A,N,B,M].map(Number),p=fisher(a,n,b,m),digits=printed.split('.')[1].length;assert.equal(p.toFixed(digits),printed);console.log(JSON.stringify({source,phase,subgroup,p,rd_pp:100*(a/n-b/m)}))}
for(const phase of ['efficacy','rescue']){const group=rows.filter(r=>r[0]==='US_label'&&r[1]===phase),total=group.find(r=>r[2]==='all'),parts=group.filter(r=>r[2]!=='all');for(let j=3;j<=6;j++)assert.equal(Number(total[j]),parts.reduce((s,r)=>s+Number(r[j]),0))}
