// Independent Node/JS, no AllMeta. Aggregate facts only. Human review pending.
const rows=[["review-selected",3,9,1,10],["primary-total-Mayo",3,9,0,9],["primary-partial-Mayo",3,9,1,9],["combined-FMT-total-Mayo",4,18,0,9],["combined-FMT-partial-Mayo",5,18,1,9]];
function calc([scenario,a,n,c,m]){let x=a,y=c,N=n,M=m;let cc=(a===0||c===0||a===n||c===m)?0.5:0;x+=cc;y+=cc;N+=2*cc;M+=2*cc;let l=Math.log((x/N)/(y/M)),s=Math.sqrt(1/x-1/N+1/y-1/M);return {scenario,a,n,c,m,continuity:cc,rr:Math.exp(l),lo:Math.exp(l-1.959963984540054*s),hi:Math.exp(l+1.959963984540054*s),rd:a/n-c/m}}
console.log(JSON.stringify(rows.map(calc),null,2));
