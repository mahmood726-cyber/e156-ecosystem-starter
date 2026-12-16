// Independent diagnostic calculation; no AllMeta execution.
function calc(a,n,c,m){if(![a,n,c,m].every(Number.isInteger)||a<=0||c<=0||a>=n||c>=m||n<=0||m<=0)throw Error("Interior binomial counts only; no automatic correction");const p=a/n,q=c/m,y=Math.log(p/q),s=Math.sqrt(1/a-1/n+1/c-1/m),d=p-q,t=Math.sqrt(p*(1-p)/n+q*(1-q)/m),z=1.959963984540054;return [Math.exp(y),Math.exp(y-z*s),Math.exp(y+z*s),d,d-z*t,d+z*t]}
const inputs=[[11,363,3,92],[10,363,3,92],[9,363,3,92],[5,91,3,92],[4,91,3,92],[3,91,3,92]];
for(const input of inputs) console.log(JSON.stringify(calc(...input)));
