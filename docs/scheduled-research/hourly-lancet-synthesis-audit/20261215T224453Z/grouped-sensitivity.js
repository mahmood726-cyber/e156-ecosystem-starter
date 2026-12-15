// Node.js, no dependencies; independently calculated grouped-data sensitivity, NOT the adjusted KM model.
const assert = require('node:assert/strict');
const rows = [[0,235,0,0,239,2,0],[6,235,0,0,239,0,0],[12,235,0,0,239,0,0],[18,235,0,0,239,0,0],[24,234,0,1,236,2,1],[30,234,0,1,233,3,3],[36,234,0,1,233,3,3],[42,234,0,1,233,3,3],[48,234,0,1,231,3,5],[54,233,0,2,230,3,6],[60,233,0,2,230,3,6],[66,233,0,2,230,3,6],[72,233,0,2,227,3,9],[78,232,1,2,226,4,9],[84,232,1,2,226,4,9],[90,232,1,2,226,4,9],[96,232,1,2,221,5,13],[102,0,233,2,0,224,15]];
for (const [w,a,c,e,b,d,f] of rows) {assert.equal(a+c+e,235);assert.equal(b+d+f,w===0?241:239);}
function grouped(arm){
 let eventFirst=1,censorFirst=1, out=[];
 // start at week 6; week 0-6 shows a change in displayed censor counts, no events.
 for(let i=2;i<rows.length;i++){
 const p=rows[i-1],r=rows[i],n=p[arm],dc=r[arm+1]-p[arm+1],de=r[arm+2]-p[arm+2];
 assert.ok(dc>=0&&de>=0&&dc+de<=n);
 if(de){eventFirst*=1-de/n;censorFirst*=1-de/(n-dc);}
 if(r[0]>=96)out.push({week:r[0],eventFirstRisk:100*(1-eventFirst),censorFirstRisk:100*(1-censorFirst)});
 } return out;
}
console.log(JSON.stringify({lai:grouped(1),control:grouped(4)},null,2));
const scenarios=[];
for(let i=0;i<=1;i++)for(let j=0;j<=6;j++)scenarios.push({additionalLAI:i,additionalControl:j,RDpp:100*((2+i)/235-(15+j)/241)});
console.log(JSON.stringify(scenarios,null,2));
