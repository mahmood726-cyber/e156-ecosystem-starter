// Independent executable aggregate analysis; Node.js. No AllMeta.
function calculate(){
const rows=[["clinical_response_week2",5,5,2,4,.167],["clinical_remission_week12",4,5,1,4,.206],["endoscopic_remission_week12",3,5,0,4,.167]];
function choose(n,k){if(k<0||k>n)return 0;let a=1;for(let j=1;j<=k;j++)a*= (n-j+1)/j;return a}
function fisher(a,n,b,m){const k=a+b;const prob=x=>choose(n,x)*choose(m,k-x)/choose(n+m,k);let sum=0;for(let x=Math.max(0,k-m);x<=Math.min(n,k);x++)if(prob(x)<=prob(a)+1e-12)sum+=prob(x);return sum}
const z=1.959963984540054;
function wilson(a,n){const p=a/n,d=1+z*z/n,c=(p+z*z/(2*n))/d,h=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;return [c-h,c+h]}
return rows.map(([outcome,a,n,b,m,publishedP])=>{const p=a/n,q=b/m,rd=p-q,[l,u]=wilson(a,n),[l2,u2]=wilson(b,m),pValue=fisher(a,n,b,m);let rr=null,rrCI=null;if(a&&b){rr=p/q;const se=Math.sqrt(1/a-1/n+1/b-1/m);rrCI=[Math.exp(Math.log(rr)-z*se),Math.exp(Math.log(rr)+z*se)]}return {outcome,TET:[a,n],NJT:[b,m],publishedP,pValue,match3dp:Math.abs(pValue-publishedP)<.0005,rd,rdCI:[rd-Math.hypot(p-l,u2-q),rd+Math.hypot(u-p,q-l2)],rr,rrCI}})
}
console.log(JSON.stringify(calculate(),null,2));
