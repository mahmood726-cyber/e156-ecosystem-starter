// Node.js; independent aggregate calculation, not AllMeta. PATH rows deliberately control minus treatment for benefit.
const fs=require('node:fs');
function choose(n,k){if(k<0||k>n)return 0;let a=1;for(let i=1;i<=Math.min(k,n-k);i++)a=a*(n-i+1)/i;return a}
function fisher(a,n,b,m){const k=a+b,N=n+m;const pr=x=>choose(n,x)*choose(m,k-x)/choose(N,k);let p=0;for(let x=Math.max(0,k-m);x<=Math.min(k,n);x++)if(pr(x)<=pr(a)*(1+1e-10))p+=pr(x);return p}
function wilson(a,n){const p=a/n,z=1.95996398454,d=1+z*z/n,c=(p+z*z/(2*n))/d,h=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;return[c-h,c+h]}
function calc(a,n,b,m){const p=a/n,q=b/m,d=p-q,se=Math.sqrt(p*(1-p)/n+q*(1-q)/m),z=1.95996398454;const [l,u]=wilson(a,n),[v,w]=wilson(b,m);const pooled=(a+b)/(n+m),x=Math.abs(d)/Math.sqrt(pooled*(1-pooled)*(1/n+1/m));let integral=0;const step=x/20000;for(let i=0;i<20000;i++)integral+=Math.exp(-(((i+.5)*step)**2)/2)*step/Math.sqrt(2*Math.PI);return {rd:d,wald:[d-z*se,d+z*se],newcombe:[d-Math.hypot(p-l,w-q),d+Math.hypot(u-p,q-v)],pearson_p:1-2*integral,fisher_p:fisher(a,n,b,m),rr:p/q}}
const rows=fs.readFileSync(process.argv[2]||'ice-path-counts.csv','utf8').trim().split('\n').slice(1);
for(const row of rows){const [name,a,n,b,m]=row.split(',');console.log(JSON.stringify({name,...calc(+a,+n,+b,+m)}))}
