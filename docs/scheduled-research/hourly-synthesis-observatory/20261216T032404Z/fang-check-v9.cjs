// Independent aggregate-count checks; not AllMeta. Node.js.
const z=1.959963984540054;
function wilson(a,n){const p=a/n,d=1+z*z/n,c=(p+z*z/(2*n))/d,h=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;return [c-h,c+h]}
function choose(n,k){if(k<0||k>n)return 0;let c=1;for(let i=1;i<=k;i++)c*= (n-i+1)/i;return c}
function check(a,b){const n=10,p=a/n,q=b/n,d=p-q,rr=p/q,se=Math.sqrt(1/a-1/n+1/b-1/n),[l1,u1]=wilson(a,n),[l2,u2]=wilson(b,n),s=a+b,prob=x=>choose(n,x)*choose(n,s-x)/choose(2*n,s),obs=prob(a);let fisher=0;for(let x=0;x<=n;x++)if(prob(x)<=obs+1e-12)fisher+=prob(x);return {a,b,n,rr,rr95:[Math.exp(Math.log(rr)-z*se),Math.exp(Math.log(rr)+z*se)],rd:d,rd95:[d-Math.hypot(p-l1,u2-q),d+Math.hypot(u1-p,q-l2)],fisher}}
const rows=[[9,5],[8,5],[10,5],[9,4],[9,6]].map(([a,b])=>check(a,b));
console.log(JSON.stringify(rows,null,2));