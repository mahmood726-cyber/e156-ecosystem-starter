// Independent continuity-corrected Wald interval compatibility test, not recovered SAP.
function cc(a,n,b,m){const d=a/n-b/m,p=a/n,q=b/m,half=1.95996398454*Math.sqrt(p*(1-p)/n+q*(1-q)/m)+0.5*(1/n+1/m);return [d-half,d+half].map(x=>100*x)}
const rows=[[32,59,12,58],[28,59,12,58],[28,59,13,58]];
for(const r of rows)console.log(JSON.stringify({counts:r,ci:cc(...r)}));
