// Experimental Synthesis independent arithmetic reference, NOT a clinical analysis engine.
// Independent two-arm binary outcomes only. Wald intervals on log scale.
// No automatic zero-cell corrections, imputed data, shared controls, adjusted effects,
// REML or Hartung-Knapp. Use the exact declared model before comparison.
const Z95=1.959963984540054;
const finite=x=>typeof x==="number"&&Number.isFinite(x);
function ratio(log,variance){
  if(!finite(log)||!finite(variance)||variance<=0)throw Error("Invalid log effect or variance");
  const se=Math.sqrt(variance);
  const estimate=Math.exp(log), lower=Math.exp(log-Z95*se), upper=Math.exp(log+Z95*se);
  if(![estimate,lower,upper].every(x=>finite(x)&&x>0))throw Error("Ratio outside numeric range");
  return {log,variance,se,estimate,lower,upper};
}
function binaryEffect(a,b,c,d,measure="OR"){
  if(![a,b,c,d].every(x=>Number.isSafeInteger(x)&&x>=0)||!Number.isSafeInteger(a+b+c+d)||a+b===0||c+d===0)throw Error("Invalid two-arm counts");
  if(!["OR","RR"].includes(measure))throw Error("Only OR or RR supported");
  // Conservative hold even for RR cases where a zero non-event cell may be estimable.
  if([a,b,c,d].some(x=>x===0))return {status:"HOLD_ZERO_CELL",measure};
  const log=measure==="OR"?Math.log(a)+Math.log(d)-Math.log(b)-Math.log(c):Math.log(a/(a+b))-Math.log(c/(c+d));
  const variance=measure==="OR"?1/a+1/b+1/c+1/d:b/(a*(a+b))+d/(c*(c+d));
  return {status:"CALCULATED",measure,...ratio(log,variance)};
}
function pool(rows,method){
  if(!["IV_FIXED","IV_DL"].includes(method))throw Error("Explicit supported method required");
  if(!Array.isArray(rows)||rows.length<2)throw Error("At least two independent effects required");
  const measure=rows[0]?.measure;
  if(!["OR","RR"].includes(measure)||rows.some(r=>r.status!=="CALCULATED"||r.measure!==measure||!finite(r.log)||!finite(r.variance)||r.variance<=0))return {status:"HOLD_INVALID_OR_UNSUPPORTED_ROW"};
  // Caller must establish independent study effects, common outcome and orientation.
  const w=rows.map(r=>1/r.variance);
  const sw=w.reduce((a,b)=>a+b,0);
  const fixed=rows.reduce((s,r,i)=>s+w[i]*r.log,0)/sw;
  const q=rows.reduce((s,r,i)=>s+w[i]*(r.log-fixed)**2,0);
  const df=rows.length-1;
  const C=sw-w.reduce((s,x)=>s+x*x,0)/sw;
  if(!finite(q)||!finite(C)||C<=0)throw Error("Degenerate weights");
  const dlTau2=Math.max(0,(q-df)/C);
  const tau2=method==="IV_DL"?dlTau2:0;
  const rw=rows.map(r=>1/(r.variance+tau2));
  const sum=rw.reduce((a,b)=>a+b,0);
  const mean=rows.reduce((s,r,i)=>s+rw[i]*r.log,0)/sum;
  return {status:"CALCULATED",measure,method,...ratio(mean,1/sum),q,df,i2:q>0?Math.max(0,1-df/q):0,tau2,weights:rw.map(x=>x/sum)};
}
// Compare positive displayed ratios at their own decimal precision (nearest rounding).
// Deliberately no automatic reciprocal: orient explicitly using reverseRatio first.
function compareRatio(calculated,reported){
  if(!finite(calculated)||calculated<=0||typeof reported!=="string"||!/^\d+(?:\.\d{1,12})?$/.test(reported))throw Error("Supply positive numeric ratio and decimal string");
  const p=Number(reported), decimals=(reported.split(".")[1]||"").length;
  if(!finite(p)||p<0)throw Error("Invalid displayed ratio");
  const half=.5*10**(-decimals);
  return {status:Math.abs(calculated-p)<=half+1e-12*Math.max(1,p)?"COMPATIBLE_WITH_ROUNDING":"MISMATCH_UNDER_ASSUMPTIONS",calculated,reported,range:[Math.max(0,p-half),p+half]};
}
function reverseRatio(r){
  if(![r.estimate,r.lower,r.upper].every(x=>finite(x)&&x>0)||r.lower>r.estimate||r.estimate>r.upper)throw Error("Invalid ratio interval");
  return {estimate:1/r.estimate,lower:1/r.upper,upper:1/r.lower};
}
// Mantel-Haenszel common odds ratio with Robins–Breslow–Greenland
// large-sample log variance. No continuity correction. Independent strata only.
function mantelHaenszelOR(tables){
  if(!Array.isArray(tables)||tables.length<2)throw Error("At least two strata required");
  let R=0,S=0,PR=0,PSQR=0,QS=0,informative=0;
  for(const t of tables){
    if(!Array.isArray(t)||t.length!==4||!t.every(x=>Number.isSafeInteger(x)&&x>=0))throw Error("Invalid 2x2 cells");
    const [a,b,c,d]=t,n=a+b+c+d;
    if(!Number.isSafeInteger(n)||a+b===0||c+d===0)throw Error("Invalid arm totals");
    const r=a*d/n,s=b*c/n,p=(a+d)/n,q=(b+c)/n;
    R+=r;S+=s;PR+=p*r;PSQR+=p*s+q*r;QS+=q*s;
    if(r+s>0)informative++;
  }
  if(R===0||S===0||informative===0)return {status:"HOLD_NONFINITE_MH_OR",informative};
  const variance=.5*(PR/(R*R)+PSQR/(R*S)+QS/(S*S));
  return {status:"CALCULATED",method:"MH_OR_RBG",measure:"OR",informative,strata:tables.length,...ratio(Math.log(R)-Math.log(S),variance)};
}

function selfTest(){
  let count=0;const assert=(v,m)=>{if(!v)throw Error(m);count++};
  const close=(a,b)=>Math.abs(a-b)<1e-10;
  const or=binaryEffect(20,80,40,60);
  const rr=binaryEffect(20,80,40,60,"RR");
  assert(close(or.estimate,.375),"OR known control");
  assert(close(or.variance,1/20+1/80+1/40+1/60),"OR variance");
  assert(close(rr.estimate,.5),"RR known control");
  assert(close(rr.variance,.055),"RR variance");
  assert(close(or.lower*or.upper,or.estimate**2),"Wald symmetry");
  const rev=binaryEffect(40,60,20,80);
  assert(close(rev.estimate,1/or.estimate)&&close(rev.lower,1/or.upper),"group reversal");
  assert(close(reverseRatio(or).upper,rev.upper),"interval reversal");
  assert(binaryEffect(0,100,20,80).status==="HOLD_ZERO_CELL","zero cell hold");
  let bad=false;try{binaryEffect(-1,20,10,20)}catch{bad=true}assert(bad,"invalid counts");
  const fixed=pool([or,or],"IV_FIXED");
  assert(close(fixed.estimate,or.estimate)&&close(fixed.variance,or.variance/2),"identical studies");
  const random=pool([or,or],"IV_DL");
  assert(close(random.tau2,0)&&close(random.i2,0),"no heterogeneity");
  const different=pool([or,rev],"IV_DL");
  assert(different.tau2>0&&different.i2>0&&close(different.estimate,1),"heterogeneous symmetric control");
  assert(close(different.weights.reduce((a,b)=>a+b,0),1),"weights sum");
  assert(pool([or,rr],"IV_FIXED").status==="HOLD_INVALID_OR_UNSUPPORTED_ROW","mixed measures held");
  assert(compareRatio(.375,"0.38").status==="COMPATIBLE_WITH_ROUNDING","rounding tie");
  assert(compareRatio(.375,"0.40").status==="MISMATCH_UNDER_ASSUMPTIONS","rounding discrepancy");
  // Cross-package reference fixtures generated with Python statsmodels StratifiedTable
  // (shift_zeros=False, default); independently check point and interval.
  const fixtures=[
    [[[20,80,40,60],[25,75,35,65]],.48497854077253216,.3130870406019387,.7512421611499887],
    [[[0,100,20,80],[25,75,35,65]],.35135135135135137,.20302482026083107,.608042760179885],
    [[[20,80,40,60],[0,50,0,60]],.375,.19920817232354643,.7059198343108242],
    [[[12,28,8,42],[10,50,20,60],[3,17,11,29]],.8891863288302309,.504304758613852,1.5678065968518624]
  ];
  for(const [tables,est,lo,hi] of fixtures){
    const m=mantelHaenszelOR(tables);
    assert(close(m.estimate,est),"MH statsmodels point");
    assert(close(m.lower,lo)&&close(m.upper,hi),"MH statsmodels CI");
  }
  const mh=mantelHaenszelOR(fixtures[0][0]);
  const mhRev=mantelHaenszelOR(fixtures[0][0].map(([a,b,c,d])=>[c,d,a,b]));
  assert(close(mhRev.estimate,1/mh.estimate)&&close(mhRev.lower,1/mh.upper),"MH reversal");
  assert(mantelHaenszelOR([[0,20,0,30],[0,10,0,20]]).status==="HOLD_NONFINITE_MH_OR","non-estimable MH held");
  return {passed:count};
}

export {binaryEffect,pool,compareRatio,reverseRatio,mantelHaenszelOR,selfTest};
