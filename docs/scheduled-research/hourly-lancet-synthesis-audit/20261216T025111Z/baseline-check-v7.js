// Node.js dependency-free aggregate cross-report check; no individual data.
const assert=require('node:assert/strict');
const baseline=[["Enrolment",476,476],["Kenya",77,77],["South Africa",71,71],["Uganda",200,200],["Zimbabwe",128,128],["Male",220,220],["Female",256,256],["Asian",2,2],["Black",474,474],["Vertical acquisition",466,466],["Nonvertical or unknown combined",10,10],["Documented nonvertical/other",4,5],["Unknown acquisition",6,5],["TDF/3TC/DTG at entry",473,473]];
const out=baseline.map(([field,earlier,later])=>({field,earlier,later,difference:later-earlier}));
assert.equal(out.filter(x=>x.difference!==0).length,2);
assert.equal(4+6,5+5);assert.equal(77+71+200+128,476);assert.equal(220+256,476);
console.log(JSON.stringify(out,null,2));
