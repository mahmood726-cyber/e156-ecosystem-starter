// Synthesis experimental benchmark checker. No dependencies.
// Metrics are fractions, supplied as decimal strings to retain reported precision.
// For example "0.939" represents an interval of +/- 0.0005 (ties allowed).
// Assumes one fixed cohort, conventional pooled binary metrics and rounding to nearest.
// Do not apply as a definitive error test to macro averages, varying cohorts or truncation.

function interval(s) {
  if (typeof s !== "string" || !/^(?:0(?:\.\d+)?|1(?:\.0+)?)$/.test(s))
    throw new Error("Use a decimal string in [0,1], e.g. '0.939'");
  const digits = (s.split(".")[1] || "").length;
  if (digits > 12) throw new Error("At most 12 decimal places");
  const half = 0.5 * 10 ** (-digits);
  return [Math.max(0, Number(s)-half), Math.min(1, Number(s)+half)];
}
function boundsCheck(v, [lo,hi]) { return v >= lo-1e-12 && v <= hi+1e-12; }
function cohort(n,p) {
  if (!Number.isSafeInteger(n) || !Number.isSafeInteger(p) || n <= 0 || p < 0 || p > n)
    throw new Error("Require integer n>0 and 0<=p<=n");
}
function metrics(tp,fp,fn,tn) {
  const div=(a,b)=>b===0?null:a/b;
  return {sensitivity:div(tp,tp+fn),specificity:div(tn,tn+fp),precision:div(tp,tp+fp),
    accuracy:div(tp+tn,tp+fp+fn+tn),balancedAccuracy:(tp+fn===0||tn+fp===0)?null:.5*(tp/(tp+fn)+tn/(tn+fp)),f1:div(2*tp,2*tp+fp+fn),
    workloadReduction:div(tn+fn,tp+fp+fn+tn),npv:div(tn,tn+fn)};
}
// This linear identity also holds for means when all three metrics use
// exactly the same cases and weights. Unlike F1, averaging is not itself
// a sufficient explanation for breaking the identity.
function balancedAccuracyCheck(sensitivity,specificity,reported) {
  const s=interval(sensitivity),t=interval(specificity),a=interval(reported);
  const lo=(s[0]+t[0])/2,hi=(s[1]+t[1])/2;
  return {expected:(Number(sensitivity)+Number(specificity))/2,
    feasibleInterval:[lo,hi],reportedInterval:a,
    status:hi+1e-12>=a[0]&&lo-1e-12<=a[1]?"COMPATIBLE":"INCOMPATIBLE_UNDER_ASSUMPTIONS"};
}

function workloadCheck(n,p,sensitivity,specificity,reported) {
  cohort(n,p);
  if(p===0 || p===n) throw new Error("Both reference classes required");
  const s=interval(sensitivity),t=interval(specificity),w=interval(reported);
  const lo=((n-p)*t[0]+p*(1-s[1]))/n;
  const hi=((n-p)*t[1]+p*(1-s[0]))/n;
  return {expected:((n-p)*Number(specificity)+p*(1-Number(sensitivity)))/n,
    feasibleInterval:[lo,hi],reportedInterval:w,
    status:hi+1e-12>=w[0]&&lo-1e-12<=w[1]?"COMPATIBLE":"INCOMPATIBLE_UNDER_ASSUMPTIONS"};
}
function enumerateMatrices(n,p,reported,{maxCandidates=100,maxEvaluations=10000000}={}) {
  cohort(n,p);
  if(!Number.isSafeInteger(maxCandidates)||maxCandidates<0||!Number.isSafeInteger(maxEvaluations)||maxEvaluations<1)
    throw new Error("Invalid limits");
  const allowed=Object.keys(metrics(1,1,1,1));
  const entries=Object.entries(reported);
  if(!entries.length||entries.some(([k])=>!allowed.includes(k))) throw new Error("Supply supported metric keys");
  const ranges=entries.map(([k,v])=>[k,interval(v)]);
  // Reject oversized exhaustive searches, rather than silently sampling.
  if((p+1)*(n-p+1)>maxEvaluations) return {status:"HOLD_SEARCH_LIMIT",count:null,examples:[]};
  let count=0;const examples=[];
  for(let tp=0;tp<=p;tp++)for(let fp=0;fp<=n-p;fp++){
    const fn=p-tp,tn=n-p-fp,m=metrics(tp,fp,fn,tn);
    if(ranges.every(([k,b])=>m[k]!==null&&boundsCheck(m[k],b))){
      count++;if(examples.length<maxCandidates)examples.push({tp,fp,fn,tn,metrics:m});
    }
  }
  return {status:count===0?"INCOMPATIBLE_UNDER_ASSUMPTIONS":count===1?"UNIQUE":"MULTIPLE",
    count,examples,examplesTruncated:count>examples.length};
}
// Rank-based screening: distinguish the raw unscreened fraction from WSS
// adjusted against the specified target-recall random-sampling baseline.
// Use actual recall as the target only if that is the reported definition.
function screeningSavings(n,p,screened,found,targetRecall=0.95) {
  cohort(n,p);
  if(p===0||!Number.isSafeInteger(screened)||screened<0||screened>n||
     !Number.isSafeInteger(found)||found<0||found>p||found>screened||
     screened-found>n-p||!Number.isFinite(targetRecall)||targetRecall<=0||targetRecall>1)
    throw new Error("Invalid ranking counts or recall target");
  const actualRecall=found/p, rawSavings=(n-screened)/n;
  return {actualRecall,targetRecall,targetReached:actualRecall+1e-12>=targetRecall,
    rawSavings,adjustedWSS:rawSavings-(1-targetRecall),
    maximumRawSavings:1-Math.ceil(p*targetRecall-1e-12)/n};
}
// Reported savings may be a mean across runs: continuous interval, not
// a demand for an integer number of screened records in each run.
function screenedCountInterval(n,rawSavings) {
  if(!Number.isSafeInteger(n)||n<=0)throw new Error("Require integer n>0");
  const [lo,hi]=interval(rawSavings);
  return {expected:n*(1-Number(rawSavings)),range:[n*(1-hi),n*(1-lo)]};
}

function selfTest(){
  const assert=(x,msg)=>{if(!x)throw new Error(msg)};
  const m=enumerateMatrices(182,69,{accuracy:"0.808",precision:"0.707",sensitivity:"0.841",f1:"0.768"});
  assert(m.count===1&&m.examples[0].tp===58&&m.examples[0].fp===24,"known feasible matrix");
  assert(enumerateMatrices(182,69,{accuracy:"0.474",precision:"0.475",sensitivity:"1.000",f1:"0.643"}).count===0,"incompatible metrics");
  assert(workloadCheck(2911,91,"0.939","0.888","0.847").status==="INCOMPATIBLE_UNDER_ASSUMPTIONS","workload mismatch");
  assert(workloadCheck(2911,91,"0.939","0.888","0.862").status==="COMPATIBLE","workload control");
  assert(enumerateMatrices(100,20,{sensitivity:"0.900"},{maxCandidates:1}).count===81,"multiple matches retained");
  assert(enumerateMatrices(100000,50000,{accuracy:"0.900"}).status==="HOLD_SEARCH_LIMIT","large search hold");
  assert(metrics(0,0,1,1).precision===null,"undefined precision");
  const rank=screeningSavings(1000,100,200,95,.95);
  assert(rank.targetReached&&Math.abs(rank.rawSavings-.8)<1e-12&&Math.abs(rank.adjustedWSS-.75)<1e-12,"raw vs adjusted WSS");
  assert(!screeningSavings(1000,100,100,90,.95).targetReached,"target not reached");
  assert(Math.abs(screeningSavings(1000,100,95,95,.95).maximumRawSavings-.905)<1e-12,"ranking ceiling");
  const ci=screenedCountInterval(16660,"0.8767");
  assert(Math.abs(ci.expected-2054.178)<1e-8&&ci.range[0]<ci.expected&&ci.range[1]>ci.expected,"screened count interval");
  let invalid=false;try{screeningSavings(100,90,30,10)}catch{invalid=true}
  assert(invalid,"infeasible ranking counts");
  assert(balancedAccuracyCheck("0.836","0.386","0.611").status==="COMPATIBLE","balanced accuracy control");
  assert(balancedAccuracyCheck("0.722","0.661","0.670").status==="INCOMPATIBLE_UNDER_ASSUMPTIONS","balanced accuracy discrepancy");
  assert(balancedAccuracyCheck("0.767","0.622","0.640").status==="INCOMPATIBLE_UNDER_ASSUMPTIONS","balanced accuracy discrepancy 2");
  assert(balancedAccuracyCheck("0.756","0.596","0.618").status==="INCOMPATIBLE_UNDER_ASSUMPTIONS","balanced accuracy discrepancy 3");
  assert(balancedAccuracyCheck("0.800","0.801","0.801").status==="COMPATIBLE","balanced accuracy rounding");
  assert(metrics(0,0,0,10).balancedAccuracy===null,"undefined class");
  const distinct=metrics(8,18,2,72);
  assert(Math.abs(distinct.balancedAccuracy-.8)<1e-12&&Math.abs(distinct.accuracy-.8)<1e-12,"equal class recalls");
  const unequal=metrics(9,18,1,72);
  assert(Math.abs(unequal.balancedAccuracy-.85)<1e-12&&Math.abs(unequal.accuracy-.81)<1e-12,"ordinary versus balanced accuracy");
  assert(enumerateMatrices(10,2,{sensitivity:"0.500",specificity:"0.875",balancedAccuracy:"0.688"}).count===1,"balanced accuracy enumeration");
  return {passed:21};
}

export {metrics, balancedAccuracyCheck, workloadCheck, enumerateMatrices, screeningSavings, screenedCountInterval, selfTest};
