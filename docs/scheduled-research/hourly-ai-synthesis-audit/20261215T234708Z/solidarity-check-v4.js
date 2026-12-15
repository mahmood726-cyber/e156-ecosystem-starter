// Node.js, no dependencies. Crude binary risk ratios, NOT stratified mortality rate ratios.
// Historical day-28 benchmark counts carried from prior Figure 2 transcription.
const rows = [
  ["interim_reference_day28",285,2743,289,2708],
  ["interim_all_inhospital",301,2743,303,2708],
  ["final_all_inhospital",602,4146,643,4129]
];
const results=rows.map(([name,a,n,c,m])=>{
  const rr=(a/n)/(c/m), se=Math.sqrt(1/a-1/n+1/c-1/m);
  return {name,total:n+m,risk_t:a/n,risk_c:c/m,rd:a/n-c/m,rr,low:Math.exp(Math.log(rr)-1.959963984540054*se),high:Math.exp(Math.log(rr)+1.959963984540054*se)};
});
const ref_total=2743+2708+193+200+541+521+158+78;
if(ref_total!==7142)throw Error("Reference denominator mismatch");
if(4146+4129!==8275)throw Error("Final denominator mismatch");
if(301-285!==16||303-289!==14)throw Error("Historical event delta mismatch");
console.log(JSON.stringify({results,ref_total,final_minus_interim_n:8275-5451},null,2));
