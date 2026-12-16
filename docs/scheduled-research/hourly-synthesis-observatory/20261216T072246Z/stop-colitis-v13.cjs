// Independent aggregate analysis; Node.js, no dependencies. Human review pending.
function rr(a,n,b,m){const r=(a/n)/(b/m),s=Math.sqrt(1/a-1/n+1/b-1/m);return {rr:r,lo:Math.exp(Math.log(r)-1.959963984540054*s),hi:Math.exp(Math.log(r)+1.959963984540054*s),rd:a/n-b/m};}
const scenarios=[];
for(const [endpoint,a,b] of [['remission',6,2],['response',9,2]]){
 const observed=rr(a,12,b,8),missingFailure=rr(a,14,b,16);
 const grid=[];for(let i=0;i<=2;i++)for(let j=0;j<=8;j++)grid.push({colonicMissingEvents:i,ngMissingEvents:j,...rr(a+i,14,b+j,16)});
 const min=grid.reduce((x,y)=>x.rr<y.rr?x:y),max=grid.reduce((x,y)=>x.rr>y.rr?x:y);
 if(grid.length!==27||Math.abs(observed.rr-(endpoint==='remission'?2:3))>1e-12)throw Error('invariant');
 scenarios.push({endpoint,observed,missingFailure,min,max,grid});
}
console.log(JSON.stringify(scenarios,null,2));
