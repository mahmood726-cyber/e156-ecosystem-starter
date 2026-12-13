// Experimental source-linked batch audit. Each row is one declared check.
// Input is manually transcribed/verified JSON; not a PDF parser.
// Conditional arithmetic discrepancies are not automatically software errors.
import {metrics, enumerateMatrices, balancedAccuracyCheck, workloadCheck} from "./synthesis-ai-benchmark-checker.mjs";
function decimalInterval(s) {
  if(typeof s!=="string"||!/^(?:0(?:\.\d+)?|1(?:\.0+)?)$/.test(s))throw Error("Expected fraction string in [0,1]");
  const d=(s.split(".")[1]||"").length;
  if(d>12)throw Error("Maximum 12 decimal places");
  const e=.5*10**(-d);return [Math.max(0,Number(s)-e),Math.min(1,Number(s)+e)];
}
function match(value,reported){
  const range=decimalInterval(reported);
  if(value===null)return {status:"HOLD_UNDEFINED",value,reported,range};
  return {status:value>=range[0]-1e-12&&value<=range[1]+1e-12?"COMPATIBLE":"INCOMPATIBLE_UNDER_ASSUMPTIONS",value,reported,range};
}
// Complement identity, applicable only to rates with the same denominator.
function complementCheck(rate,reported){
  const r=decimalInterval(rate), a=decimalInterval(reported);
  const lo=1-r[1],hi=1-r[0];
  return {expected:1-Number(rate),feasibleInterval:[lo,hi],reportedInterval:a,
    status:hi+1e-12>=a[0]&&lo-1e-12<=a[1]?"COMPATIBLE":"INCOMPATIBLE_UNDER_ASSUMPTIONS"};
}
// Source provenance is deliberately separate from arithmetic compatibility.
function sourceEvidence(row){
  const e=row.evidence;
  if(e===undefined)return {status:"NOT_RECORDED"};
  if(!e||typeof e!=="object"||!["TEXT_INSPECTED","RENDER_INSPECTED","SOURCE_UNAVAILABLE","UNVERIFIED"].includes(e.status))
    throw Error("Invalid evidence status");
  if(!/^\d{4}-\d{2}-\d{2}$/.test(e.accessDate||""))throw Error("Evidence requires accessDate YYYY-MM-DD");
  if(typeof e.version!=="string"||!e.version.trim())throw Error("Evidence requires version");
  if(e.status==="RENDER_INSPECTED"&&(!Number.isSafeInteger(e.page)||e.page<1))
    throw Error("Rendered evidence requires a 1-based page");
  if(e.cropSha256!==undefined&&!/^[a-f0-9]{64}$/i.test(e.cropSha256))throw Error("Invalid crop SHA256");
  return {...e,verification:"DECLARED_BY_REVIEWER_NOT_INDEPENDENTLY_VERIFIED"};
}
// Check explicitly transcribed simple cell-sum ratios. Not a symbolic algebra parser.
function metricDefinitionCheck(metric,numerator,denominator){
  const definitions={
    sensitivity:[["TP"],["TP","FN"]],
    specificity:[["TN"],["TN","FP"]],
    precision:[["TP"],["TP","FP"]],
    npv:[["TN"],["TN","FN"]],
    accuracy:[["TP","TN"],["TP","TN","FP","FN"]],
    workloadReduction:[["TN","FN"],["TP","TN","FP","FN"]]
  };
  const normal=a=>{
    if(!Array.isArray(a)||!a.length||a.some(x=>!["TP","TN","FP","FN"].includes(x))||new Set(a).size!==a.length)
      throw Error("Use distinct confusion-matrix cell labels for each sum");
    return [...a].sort().join("+");
  };
  if(!Object.hasOwn(definitions,metric))throw Error("Unsupported simple metric; review manually");
  const n=normal(numerator),d=normal(denominator);
  const matches=Object.entries(definitions).filter(([k,[a,b]])=>normal(a)===n&&normal(b)===d).map(([k])=>k);
  return {status:matches.includes(metric)?"COMPATIBLE":"INCOMPATIBLE_UNDER_ASSUMPTIONS",
    claimedMetric:metric,transcribedFormula:n+"/("+d+")",expectedFormula:normal(definitions[metric][0])+"/("+normal(definitions[metric][1])+")",matches,
    note:"For literal sums of distinct cells and conventional definitions only; inspect original equation and code separately."};
}

// One-to-one matching of unique extracted and reference units; no true-negative
// universe is assumed. Do not use for graded or many-to-one matching.
function extractionMetrics(reference,extracted,matched){
  if(![reference,extracted,matched].every(Number.isSafeInteger)||reference<0||extracted<0||matched<0||matched>Math.min(reference,extracted)||!Number.isSafeInteger(reference+extracted))
    throw Error("Invalid one-to-one extraction counts");
  return {precision:extracted?matched/extracted:null,recall:reference?matched/reference:null,
    f1:reference+extracted?2*matched/(reference+extracted):null,
    omitted:reference-matched,unmatchedOutput:extracted-matched};
}
// Necessary bounds for equally defined weighted means over identical units.
// Harmonic mean is concave on the nonnegative quadrant; Jensen gives upper bound.
// Lower bound follows F1 >= max(0, p+r-1). Passing does not prove realizability.
function macroF1Bounds(precision,recall,reported){
  const p=decimalInterval(precision),r=decimalInterval(recall),f=decimalInterval(reported);
  const harmonic=(x,y)=>x+y?2*x*y/(x+y):0;
  const lo=Math.max(0,p[0]+r[0]-1),hi=harmonic(p[1],r[1]);
  return {necessaryInterval:[lo,hi],reportedInterval:f,
    status:hi+1e-12>=f[0]&&lo-1e-12<=f[1]?"NOT_RULED_OUT":"INCOMPATIBLE_UNDER_ASSUMPTIONS",
    note:"Necessary bounds only; same nonnegative normalized weights, identical defined units, conventional F1, consistent zero/zero policy."};
}

// Strict sequential subset: one fixed reference, no rescue or relabeling.
function sequentialMetrics(stages){
  if(!Array.isArray(stages)||stages.length<2)throw Error("Need initial and subsequent stage counts");
  for(const [i,s] of stages.entries()){
    if(!s||typeof s.name!=="string"||!s.name.trim()||![s.total,s.positive].every(Number.isSafeInteger)||s.total<0||s.positive<0||s.positive>s.total)
      throw Error("Invalid stage counts");
    if(i){const p=stages[i-1];if(s.positive>p.positive||s.total-s.positive>p.total-p.positive)
      throw Error("Not a strict sequential subset: check rescues, reference labels and counting units");}
  }
  const step=(a,b)=>({...metrics(b.positive,b.total-b.positive,a.positive-b.positive,(a.total-a.positive)-(b.total-b.positive)),input:a.total,advanced:b.total,referencePositive:a.positive});
  return {stages:stages.slice(1).map((s,i)=>({name:s.name,conditional:step(stages[i],s),cumulative:step(stages[0],s)})),
    note:"Strict subset only; counts do not verify record identities."};
}
function zeroMissUpper(n,alpha=.05){
  if(!Number.isSafeInteger(n)||n<1||!Number.isFinite(alpha)||alpha<=0||alpha>=1)throw Error("Positive independent eligible count and 0<alpha<1 required");
  return -Math.expm1(Math.log(alpha)/n);
}

// Context only: a majority-class baseline is not a safe screening policy.
// For binary PABAK with ordinary observed agreement A, PABAK = 2A - 1.
function imbalanceContext(n,positive,correct){
  if(![n,positive,correct].every(Number.isSafeInteger)||n<=0||positive<0||positive>n||correct<0||correct>n)
    throw Error("Invalid cohort or agreement counts");
  const prevalence=positive/n,accuracy=correct/n;
  const excludeAllAccuracy=(n-positive)/n,includeAllAccuracy=prevalence;
  return {accuracy,prevalence,excludeAllAccuracy,includeAllAccuracy,
    majorityBaseline:Math.max(excludeAllAccuracy,includeAllAccuracy),
    accuracyDifferenceVsExcludeAll:accuracy-excludeAllAccuracy,
    excludeAllRecall:positive?0:null,pabak:2*accuracy-1,
    status:"CONTEXT_ONLY",
    note:"A high majority-class baseline does not imply useful screening; compare recall, false negatives and workload separately. Binary PABAK is a linear transformation of ordinary agreement."};
}

// Enumerate all binary matrices with a fixed total and exact total errors,
// when the positive-reference count is unknown. Error count fixes FP+FN.
function unknownPrevalenceMatrices(n,errors,reported,{maxEvaluations=10000000,maxExamples=100}={}){
  if(!Number.isSafeInteger(n)||n<1||!Number.isSafeInteger(errors)||errors<0||errors>n||!Number.isSafeInteger(maxEvaluations)||maxEvaluations<1||!Number.isSafeInteger(maxExamples)||maxExamples<0)
    throw Error("Invalid total, errors or search limits");
  const entries=Object.entries(reported);
  if(!entries.length||entries.some(([k])=>!Object.hasOwn(metrics(1,1,1,1),k)))throw Error("Unsupported or missing metrics");
  const ranges=entries.map(([k,v])=>[k,decimalInterval(v)]);
  // Each FP/FN split has n-errors+1 possible correct-class splits.
  if((errors+1)*(n-errors+1)>maxEvaluations)return {status:"HOLD_SEARCH_LIMIT",count:null,examples:[]};
  let count=0;const examples=[],positiveCounts=new Set();
  for(let fn=0;fn<=errors;fn++){
    const fp=errors-fn;
    for(let tp=0;tp<=n-errors;tp++){
      const tn=n-errors-tp,m=metrics(tp,fp,fn,tn);
      if(ranges.every(([k,[lo,hi]])=>m[k]!==null&&m[k]>=lo-1e-12&&m[k]<=hi+1e-12)){
        count++;positiveCounts.add(tp+fn);
        if(examples.length<maxExamples)examples.push({tp,fp,fn,tn,positive:tp+fn});
      }
    }
  }
  return {status:count?"COMPATIBLE":"INCOMPATIBLE_UNDER_ASSUMPTIONS",count,examples,
    examplesTruncated:count>examples.length,positiveCounts:[...positiveCounts].sort((a,b)=>a-b),
    note:"Conditional on exact error count, common cohort, pooled definitions and rounding; reconstructed counts are not observed data."};
}

// Post-stratification on predicted class, not on reference class.
// Assumes representative samples within each prediction stratum and a fixed
// population. Weighted cells are estimates, not observed counts.
function predictionStratifiedMetrics(populationIncluded,populationExcluded,cells){
  if(![populationIncluded,populationExcluded].every(x=>Number.isSafeInteger(x)&&x>0)||!Number.isSafeInteger(populationIncluded+populationExcluded)||
    !Array.isArray(cells)||cells.length!==4||!cells.every(x=>Number.isSafeInteger(x)&&x>=0)||!Number.isSafeInteger(cells.reduce((s,x)=>s+x,0)))throw Error("Invalid stratum populations or sample cells");
  const [tp,fp,fn,tn]=cells,ni=tp+fp,ne=fn+tn;
  if(ni===0||ne===0||ni>populationIncluded||ne>populationExcluded)throw Error("Both prediction strata must have feasible nonempty samples");
  const wi=populationIncluded/ni,we=populationExcluded/ne;
  const weighted=[tp*wi,fp*wi,fn*we,tn*we];
  return {status:"CONTEXT_ONLY",populationIncluded,populationExcluded,
    sampleIncluded:ni,sampleExcluded:ne,weights:[wi,we],
    estimatedCells:{tp:weighted[0],fp:weighted[1],fn:weighted[2],tn:weighted[3]},
    unweighted:metrics(...cells),weighted:metrics(...weighted),
    note:"Conditional post-stratified point estimates; representative within-stratum sampling and fixed reference labels required. No design-based uncertainty calculated; not observed population counts."};
}

// Bounds over independent reported speed ranges, not a probability interval.
// Report matched-extreme scenarios separately; account for any justified pairing.
function timeSavingBounds(n,humanMin,humanMax,aiMin,aiMax){
  if(!Number.isSafeInteger(n)||n<1||![humanMin,humanMax,aiMin,aiMax].every(x=>Number.isFinite(x)&&x>0)||humanMin>humanMax||aiMin>aiMax)throw Error("Invalid workload or screening speed range");
  const human=[n/humanMax,n/humanMin],ai=[n/aiMax,n/aiMin];
  return {status:"CONTEXT_ONLY",humanHours:human,aiHours:ai,
    independentBounds:[human[0]-ai[1],human[1]-ai[0]],
    matchedFast:human[0]-ai[0],matchedSlow:human[1]-ai[1],
    note:"Hours for the specified workload. Independent endpoint combinations are not confidence intervals; actual pairing, setup and adjudication costs may change the comparison."};
}
// Decompose an accuracy difference on a common fixed reference cohort.
function errorDifference(baseline,comparison){
  for(const c of [baseline,comparison]){
    if(!Array.isArray(c)||c.length!==4||!c.every(x=>Number.isSafeInteger(x)&&x>=0)||!Number.isSafeInteger(c.reduce((s,x)=>s+x,0)))throw Error("Invalid confusion matrix");
  }
  const p=baseline[0]+baseline[2],q=baseline[1]+baseline[3],n=p+q;
  if(!n||comparison[0]+comparison[2]!==p||comparison[1]+comparison[3]!==q)throw Error("Reference class counts must match");
  const extraFN=comparison[2]-baseline[2],extraFP=comparison[1]-baseline[1];
  return {status:"CONTEXT_ONLY",extraFN,extraFP,extraErrors:extraFN+extraFP,
    differenceMissesPerAll:extraFN/n,differenceFalseNegativeRate:p?extraFN/p:null,
    accuracyDeficit:(extraFN+extraFP)/n,
    note:"Marginal count decomposition only; paired inference requires record-level discordance data."};
}

// Bounds when an incorrect nonblank field is recorded as FP whether or not
// the reference field exists. Assumes mutually exclusive single-value fields.
function correctValueRecovery(correct,omitted,incorrect,{substitutionsMin=0,substitutionsMax=incorrect}={}){
  if(![correct,omitted,incorrect,substitutionsMin,substitutionsMax].every(x=>Number.isSafeInteger(x)&&x>=0)||
     !Number.isSafeInteger(correct+omitted+incorrect)||substitutionsMin>substitutionsMax||substitutionsMax>incorrect)
    throw Error("Invalid field counts or substitution bounds");
  const lowN=correct+omitted+substitutionsMin,highN=correct+omitted+substitutionsMax;
  const lower=highN?correct/highN:null,upper=lowN?correct/lowN:highN?0:null;
  return {status:highN?"CONTEXT_ONLY":"HOLD_UNDEFINED",reportedStyleRecall:correct+omitted?correct/(correct+omitted):null,
    recoveryBounds:[lower,upper],referenceCountBounds:[lowN,highN],undefinedPossible:lowN===0,
    note:"Conditional single-value field scoring. Incorrect substitutions for present reference values must count as unrecovered values; unsupported outputs for absent fields do not. Bounds are not confidence intervals."};
}

// Count reviewer-record assignments, including all calibration reviewers.
function reviewerWorkload(baselineRecords,baselineReviewers,stages){
  if(![baselineRecords,baselineReviewers].every(x=>Number.isSafeInteger(x)&&x>0)||!Array.isArray(stages)||!stages.length)throw Error("Invalid workload inputs");
  const baseline=baselineRecords*baselineReviewers;
  const counts=stages.map(s=>{
    if(!s||typeof s.name!=="string"||!s.name.trim()||!Number.isSafeInteger(s.records)||s.records<0||!Number.isSafeInteger(s.reviewers)||s.reviewers<1||!Number.isSafeInteger(s.records*s.reviewers))throw Error("Invalid reviewer stage");
    return {name:s.name,assignments:s.records*s.reviewers};
  });
  const actual=counts.reduce((a,b)=>a+b.assignments,0);
  if(!Number.isSafeInteger(baseline)||!Number.isSafeInteger(actual))throw Error("Unsafe assignment count");
  return {status:"CONTEXT_ONLY",baseline,actual,stages:counts,reduction:1-actual/baseline,
    note:"Reviewer-record assignments, not elapsed time or person-hours. Count repeated assignments explicitly; adjudication and calibration costs may remain unmeasured."};
}
// Two complete binary raters only: Cohen's kappa uses separate marginals;
// nominal Krippendorff alpha uses pooled marginals and finite-sample correction.
function binaryAgreement(cells){
  if(!Array.isArray(cells)||cells.length!==4||!cells.every(x=>Number.isSafeInteger(x)&&x>=0))throw Error("Invalid paired counts");
  const [tp,fp,fn,tn]=cells,n=tp+fp+fn+tn;
  if(!Number.isSafeInteger(2*n)||n===0)throw Error("Invalid paired sample size");
  const a=(tp+fp)/n,b=(tp+fn)/n,disagreement=(fp+fn)/n,p=(a+b)/2;
  const dK=a*(1-b)+(1-a)*b,dA=2*p*(1-p)*(2*n/(2*n-1));
  return {status:"CONTEXT_ONLY",observedAgreement:1-disagreement,cohenKappa:dK?1-disagreement/dK:null,
    nominalKrippendorffAlpha:dA?1-disagreement/dA:null,
    note:"Two complete binary raters only; not a multi-rater or missing-rating implementation. Undefined chance correction returned as null."};
}

// Exact, two-sided conditional McNemar test. Marginal counts do not
// identify pairing: enumerate every feasible overlap, rather than guessing.
function exactMcNemar(b,c){
  if(![b,c].every(x=>Number.isSafeInteger(x)&&x>=0)||!Number.isSafeInteger(b+c)||b+c>2000)throw Error("Exact test supports up to 2000 discordances");
  const n=b+c,k=Math.min(b,c);
  if(n===0||b===c)return 1;
  let lp=-n*Math.log(2);
  for(let j=1;j<=k;j++)lp+=Math.log(n-j+1)-Math.log(j);
  let term=1,sum=1;
  for(let j=k;j>0;j--){term*=j/(n-j+1);sum+=term;}
  return Math.min(1,2*Math.exp(lp+Math.log(sum)));
}
function pairedMcNemarBounds(n,a,b){
  if(![n,a,b].every(Number.isSafeInteger)||n<1||a<0||b<0||a>n||b>n)throw Error("Invalid common cohort or marginal counts");
  if(n>2000)return {status:"HOLD_SEARCH_LIMIT"};
  const low=Math.max(0,a+b-n),high=Math.min(a,b);
  let min=1,max=0;
  for(let both=low;both<=high;both++){
    const p=exactMcNemar(a-both,b-both);
    min=Math.min(min,p);max=Math.max(max,p);
  }
  return {status:"CONTEXT_ONLY",possiblePairings:high-low+1,overlapBounds:[low,high],discordanceBounds:[a+b-2*high,a+b-2*low],exactPBounds:[min,max],
    note:"Same paired records, fixed binary marginals, exact two-sided conditional test only. Not a confidence interval; other test variants require separate checks."};
}

// Reference-class stratified sampling: reweight the positive and negative
// reference strata, not the prediction strata. Conditional point estimates.
function referenceStratifiedMetrics(populationPositive,populationNegative,cells){
  if(![populationPositive,populationNegative].every(x=>Number.isSafeInteger(x)&&x>0)||!Number.isSafeInteger(populationPositive+populationNegative)||
     !Array.isArray(cells)||cells.length!==4||!cells.every(x=>Number.isSafeInteger(x)&&x>=0)||!Number.isSafeInteger(cells.reduce((s,x)=>s+x,0)))throw Error("Invalid reference strata or sample cells");
  const [tp,fp,fn,tn]=cells,np=tp+fn,nn=fp+tn;
  if(np===0||nn===0||np>populationPositive||nn>populationNegative)throw Error("Both reference strata must have feasible nonempty samples");
  const wp=populationPositive/np,wn=populationNegative/nn;
  const weighted=[tp*wp,fp*wn,fn*wp,tn*wn];
  return {status:"CONTEXT_ONLY",populationPositive,populationNegative,samplePositive:np,sampleNegative:nn,weights:[wp,wn],
    estimatedCells:{tp:weighted[0],fp:weighted[1],fn:weighted[2],tn:weighted[3]},
    unweighted:metrics(...cells),weighted:metrics(...weighted),
    note:"Conditional post-stratified estimates assuming representative sampling within fixed reference strata. No sampling uncertainty computed; weighted cells are not observed counts. Sensitivity and specificity remain unchanged; predictive values and ordinary accuracy depend on prevalence."};
}

// Evaluate one unchanged, explicitly supplied decision threshold on holdout
// reviews. Strictly reject malformed inputs instead of treating them as misses.
function lockedThresholdMetrics(reviews,threshold){
  if(!Array.isArray(reviews)||reviews.length===0||!Number.isFinite(threshold))throw Error("Nonempty review list and finite locked threshold required");
  const ids=new Set(),pooled=[0,0,0,0],perReview=[];
  for(const r of reviews){
    if(!r||typeof r.id!=="string"||!r.id.trim()||ids.has(r.id)||!Array.isArray(r.labels)||!Array.isArray(r.scores)||r.labels.length===0||r.labels.length!==r.scores.length)
      throw Error("Unique review ID and equally sized nonempty label/score arrays required");
    ids.add(r.id);
    const cells=[0,0,0,0];
    for(let i=0;i<r.labels.length;i++){
      const label=r.labels[i],score=r.scores[i];
      if((label!==0&&label!==1)||!Number.isFinite(score))throw Error("Nonbinary label or nonfinite score in "+r.id+" at index "+i);
      const predicted=score>=threshold;
      cells[label===1?(predicted?0:2):(predicted?1:3)]++;
    }
    cells.forEach((v,i)=>pooled[i]+=v);
    perReview.push({id:r.id,cells,metrics:metrics(...cells)});
  }
  if(!Number.isSafeInteger(pooled.reduce((a,b)=>a+b,0)))throw Error("Unsafe pooled count");
  return {status:"CONTEXT_ONLY",threshold,comparator:">=",pooledCells:pooled,pooledMetrics:metrics(...pooled),perReview,
    note:"Fixed-threshold descriptive evaluation only. Caller must establish validation/holdout separation, record identity and fixed threshold provenance; no design-aware confidence intervals calculated."};
}

// Evaluate coverage by stable record ID. Unscreened records require an
// explicit human-review route; they do not disappear from the denominator.
function screeningCoverage(reference,predictions){
  if(!Array.isArray(reference)||!reference.length||!Array.isArray(predictions))throw Error("Require reference and prediction arrays");
  const ref=new Map(),pred=new Map();
  for(const r of reference){
    if(!r||typeof r.id!=="string"||!r.id.trim()||ref.has(r.id)||(r.label!==0&&r.label!==1))throw Error("Invalid or duplicate reference ID/label");
    ref.set(r.id,r.label);
  }
  for(const p of predictions){
    if(!p||typeof p.id!=="string"||!p.id.trim()||pred.has(p.id)||!["include","exclude","abstain"].includes(p.decision))throw Error("Invalid or duplicate prediction ID/decision");
    pred.set(p.id,p.decision);
  }
  const cells=[0,0,0,0],unresolved={missing:[0,0],abstain:[0,0]};
  let positive=0,negative=0;
  for(const [id,label] of ref){
    if(label===1)positive++;else negative++;
    if(!pred.has(id)){unresolved.missing[label]++;continue;}
    const d=pred.get(id);
    if(d==="abstain"){unresolved.abstain[label]++;continue;}
    cells[label===1?(d==="include"?0:2):(d==="include"?1:3)]++;
  }
  const [tp,fp,fn,tn]=cells,decided=tp+fp+fn+tn;
  const extraIds=[...pred.keys()].filter(id=>!ref.has(id));
  const div=(a,b)=>b?a/b:null;
  const unresolvedPositive=unresolved.missing[1]+unresolved.abstain[1];
  return {status:"CONTEXT_ONLY",referenceCount:ref.size,positive,negative,cells,decided,unresolved,extraIds,
    conditionalMetrics:metrics(...cells),coverage:decided/ref.size,positiveCoverage:div(tp+fn,positive),
    automaticPositiveRecovery:div(tp,positive),
    retainedOrRoutedPositiveFraction:div(tp+unresolvedPositive,positive),
    autoExclusionFraction:(tn+fn)/ref.size,correctAutoExclusionFraction:tn/ref.size,
    note:"Unresolved positives are retained only if routed to human review; routing does not establish final recovery. Extra prediction IDs are not evaluated. Reference labels and actual human decisions require verification."};
}

// Compare raw-retrieval and deduplicated screening denominators explicitly.
// Neither denominator establishes a comparable workload unless the actual
// screening population and manual comparator have been confirmed.
function dedupWorkload(retrieved,duplicates,screened){
  if(![retrieved,duplicates,screened].every(Number.isSafeInteger)||retrieved<=0||duplicates<0||duplicates>=retrieved||screened<0||screened>retrieved)throw Error("Invalid retrieved, duplicate or screened counts");
  const unique=retrieved-duplicates;
  const raw=1-screened/retrieved;
  const deduplicated=screened<=unique?1-screened/unique:null;
  return {status:"CONTEXT_ONLY",retrieved,duplicates,unique,screened,
    rawDenominatorSaving:raw,deduplicatedDenominatorSaving:deduplicated,
    difference:deduplicated===null?null:raw-deduplicated,
    note:"Raw-retrieval savings may credit deduplication as if it were screening automation. Use the confirmed matched manual comparator. If screened exceeds unique, the deduplicated fraction is withheld. These are record-count scenarios, not time savings."};
}

function setOverlap(n,a,b,intersection){
  if(![n,a,b,intersection].every(Number.isSafeInteger)||n<=0||a<0||b<0||a>n||b>n||intersection<Math.max(0,a+b-n)||intersection>Math.min(a,b))throw Error("Infeasible set cardinalities");
  const union=a+b-intersection;
  return {union,intersection,overlap:union===0?null:intersection/union};
}
function auditRows(rows){
  if(!Array.isArray(rows))throw Error("Expected array");
  const ids=new Set();
  const results=rows.map(row=>{
    const {id,source,locator,kind}=row??{};
    if(![id,source,locator,kind].every(v=>typeof v==="string"&&v.trim())||ids.has(id))throw Error("Unique id, source, locator and kind required");
    ids.add(id);
    let result,evidence;
    try{
      evidence=sourceEvidence(row);
      if(kind==="counts"){
        const cells=row.cells;
        if(!Array.isArray(cells)||cells.length!==4||!cells.every(x=>Number.isSafeInteger(x)&&x>=0)||!Number.isSafeInteger(cells.reduce((s,x)=>s+x,0))||cells.every(x=>x===0))throw Error("Invalid confusion matrix");
        const m=metrics(...cells);
        if(!row.metric||!Object.hasOwn(m,row.metric))throw Error("Unsupported metric");
        result=match(m[row.metric],row.reported);
      }else if(kind==="matrix"){
        result=enumerateMatrices(row.n,row.p,row.reported);
        if(["UNIQUE","MULTIPLE"].includes(result.status))result={...result,solutionStatus:result.status,status:"COMPATIBLE"};
      }else if(kind==="balanced"){
        result=balancedAccuracyCheck(row.sensitivity,row.specificity,row.reported);
      }else if(kind==="workload"){
        result=workloadCheck(row.n,row.p,row.sensitivity,row.specificity,row.reported);
      }else if(kind==="complement"){
        result=complementCheck(row.rate,row.reported);
      }else if(kind==="definition"){
        result=metricDefinitionCheck(row.metric,row.numerator,row.denominator);
      }else if(kind==="extraction"){
        const m=extractionMetrics(row.reference,row.extracted,row.matched);
        if(!["precision","recall","f1"].includes(row.metric))throw Error("Unsupported extraction metric");
        result={...m,...match(m[row.metric],row.reported)};
      }else if(kind==="macroF1"){
        result=macroF1Bounds(row.precision,row.recall,row.reported);
      }else if(kind==="sequential"){
        const m=sequentialMetrics(row.stages);
        if(!Number.isSafeInteger(row.stage)||row.stage<1||row.stage>m.stages.length||!["conditional","cumulative"].includes(row.scope))throw Error("Explicit stage and scope required");
        const s=m.stages[row.stage-1][row.scope];
        if(!Object.hasOwn(metrics(1,1,1,1),row.metric))throw Error("Unsupported sequential metric");
        result={...m,stage:row.stage,scope:row.scope,...match(s[row.metric],row.reported)};
      }else if(kind==="imbalanceContext"){
        result=imbalanceContext(row.n,row.positive,row.correct);
      }else if(kind==="unknownPrevalence"){
        result=unknownPrevalenceMatrices(row.n,row.errors,row.reported);
      }else if(kind==="predictionStratified"){
        result=predictionStratifiedMetrics(row.populationIncluded,row.populationExcluded,row.cells);
      }else if(kind==="timeSavingBounds"){
        result=timeSavingBounds(row.n,row.humanMin,row.humanMax,row.aiMin,row.aiMax);
      }else if(kind==="errorDifference"){
        result=errorDifference(row.baseline,row.comparison);
      }else if(kind==="correctValueRecovery"){
        result=correctValueRecovery(row.correct,row.omitted,row.incorrect,{substitutionsMin:row.substitutionsMin,substitutionsMax:row.substitutionsMax});
      }else if(kind==="reviewerWorkload"){
        result=reviewerWorkload(row.baselineRecords,row.baselineReviewers,row.stages);
      }else if(kind==="binaryAgreement"){
        result=binaryAgreement(row.cells);
      }else if(kind==="pairedMcNemar"){
        result=pairedMcNemarBounds(row.n,row.a,row.b);
      }else if(kind==="referenceStratified"){
        result=referenceStratifiedMetrics(row.populationPositive,row.populationNegative,row.cells);
      }else if(kind==="lockedThreshold"){
        result=lockedThresholdMetrics(row.reviews,row.threshold);
      }else if(kind==="screeningCoverage"){
        result=screeningCoverage(row.reference,row.predictions);
      }else if(kind==="dedupWorkload"){
        result=dedupWorkload(row.retrieved,row.duplicates,row.screened);
      }else if(kind==="overlap"){
        const s=setOverlap(row.n,row.a,row.b,row.intersection);
        result={...s,...match(s.overlap,row.reported)};
      }else throw Error("Unsupported check kind");
    }catch(e){result={status:"HOLD_INVALID_INPUT",reason:String(e.message||e)}}
    return {id,source,locator,kind,assumptions:row.assumptions??"Same cohort, definitions and conventional rounding; verify against source.",input:row,evidenceStatus:evidence??{status:"INVALID"},...result};
  });
  const counts={};for(const r of results)counts[r.status]=(counts[r.status]||0)+1;
  return {total:results.length,counts,results};
}
function selfTest(){
  const base={source:"synthetic",locator:"fixture",kind:"overlap",n:165,a:103,b:126,intersection:94};
  const assert=(x,m)=>{if(!x)throw Error(m)};
  const r=auditRows([{...base,id:"1",reported:"0.746"},{...base,id:"2",reported:"0.696"},{...base,id:"3",intersection:130,reported:"0.900"},{...base,id:"4",a:0,b:0,intersection:0,reported:"0.000"},{source:"synthetic",locator:"fixture",id:"5",kind:"counts",cells:[15,2,0,9],metric:"accuracy",reported:"0.962"}]);
  assert(r.total===5,"coverage");
  assert(r.counts.INCOMPATIBLE_UNDER_ASSUMPTIONS===2,"flags");
  assert(r.counts.COMPATIBLE===1,"control");
  assert(r.counts.HOLD_INVALID_INPUT===1,"invalid hold");
  assert(r.counts.HOLD_UNDEFINED===1,"undefined hold");
  assert(r.results[0].union===135,"union");
  let dup=false;try{auditRows([{...base,id:"x",reported:"0.696"},{...base,id:"x",reported:"0.696"}])}catch{dup=true}assert(dup,"duplicate ID rejected");
  assert(complementCheck("0.86","0.01").status==="INCOMPATIBLE_UNDER_ASSUMPTIONS","FNR denominator");
  assert(complementCheck("0.86","0.14").status==="COMPATIBLE","complement control");
  assert(complementCheck("0.93","0.07").status==="COMPATIBLE","topic one control");
  assert(complementCheck("1.00","0.00").status==="COMPATIBLE","boundary complement");
  const e={status:"TEXT_INSPECTED",accessDate:"2026-12-13",version:"HTML"};
  assert(auditRows([{...base,id:"e",reported:"0.696",evidence:e}]).results[0].evidenceStatus.status==="TEXT_INSPECTED","provenance preserved");
  assert(auditRows([{...base,id:"e",reported:"0.696",evidence:{...e,status:"RENDER_INSPECTED"}}]).results[0].status==="HOLD_INVALID_INPUT","render page required");
  assert(auditRows([{...base,id:"e",reported:"0.696",evidence:{...e,cropSha256:"bad"}}]).results[0].status==="HOLD_INVALID_INPUT","hash format");
  const wrong=metricDefinitionCheck("specificity",["TN"],["FN","TN"]);
  assert(wrong.status==="INCOMPATIBLE_UNDER_ASSUMPTIONS"&&wrong.matches[0]==="npv","specificity vs NPV");
  assert(metricDefinitionCheck("specificity",["TN"],["FP","TN"]).status==="COMPATIBLE","specificity control");
  assert(metricDefinitionCheck("accuracy",["TN","TP"],["FN","TN","TP","FP"]).status==="COMPATIBLE","sum order invariant");
  assert(metricDefinitionCheck("sensitivity",["TP"],["TP","FN"]).status==="COMPATIBLE","sensitivity control");
  assert(auditRows([{id:"formula",source:"synthetic",locator:"equation",kind:"definition",metric:"specificity",numerator:["TN"],denominator:["TN","TN"]}]).results[0].status==="HOLD_INVALID_INPUT","duplicate cell hold");
  assert(auditRows([{id:"formula",source:"synthetic",locator:"equation",kind:"definition",metric:"f1",numerator:["TP"],denominator:["TP","FN"]}]).results[0].status==="HOLD_INVALID_INPUT","unsupported formula hold");
  const ex=extractionMetrics(240,225,189);
  assert(Math.abs(ex.precision-.84)<1e-12,"pooled extraction precision");
  assert(Math.abs(ex.recall-.7875)<1e-12,"pooled extraction recall");
  assert(Math.abs(ex.f1-378/465)<1e-12&&ex.omitted===51&&ex.unmatchedOutput===36,"pooled extraction F1 and omissions");
  assert(extractionMetrics(0,0,0).f1===null,"empty extraction undefined");
  let badMatch=false;try{extractionMetrics(2,3,3)}catch{badMatch=true}assert(badMatch,"impossible matching count");
  assert(macroF1Bounds("0.800","0.600","0.700").status==="INCOMPATIBLE_UNDER_ASSUMPTIONS","Jensen upper bound");
  assert(macroF1Bounds("0.800","0.600","0.500").status==="NOT_RULED_OUT","macro mean not pooled identity");
  assert(macroF1Bounds("0.900","0.900","0.700").status==="INCOMPATIBLE_UNDER_ASSUMPTIONS","macro lower bound");
  assert(macroF1Bounds("0.800","0.800","0.800").status==="NOT_RULED_OUT","constant metrics");
  const stages=[{name:"start",total:14439,positive:20},{name:"abstract",total:3298,positive:20},{name:"full text",total:78,positive:20}];
  const seq=sequentialMetrics(stages);
  assert(Math.abs(seq.stages[1].conditional.specificity-3220/3278)<1e-12,"conditional specificity");
  assert(Math.abs(seq.stages[1].cumulative.specificity-14361/14419)<1e-12,"cumulative specificity");
  const row={id:"seq",source:"synthetic",locator:"fixture",kind:"sequential",stages,stage:2,metric:"specificity",reported:"0.996"};
  assert(auditRows([{...row,scope:"conditional"}]).results[0].status==="INCOMPATIBLE_UNDER_ASSUMPTIONS","stage-specific mismatch");
  assert(auditRows([{...row,scope:"cumulative"}]).results[0].status==="COMPATIBLE","cumulative control");
  assert(auditRows([row]).results[0].status==="HOLD_INVALID_INPUT","scope required");
  let rescue=false;try{sequentialMetrics([{name:"start",total:100,positive:10},{name:"one",total:20,positive:8},{name:"two",total:15,positive:9}])}catch{rescue=true}assert(rescue,"rescued positive requires different model");
  assert(Math.abs(zeroMissUpper(20)-.13910834066826516)<1e-12,"zero miss upper bound");
  assert(zeroMissUpper(299)<.01&&zeroMissUpper(298)>.01,"one-percent threshold");
  let noPos=false;try{zeroMissUpper(0)}catch{noPos=true}assert(noPos,"no eligible cases hold");
  const im=imbalanceContext(27982,129,26735);
  assert(Math.abs(im.accuracy-26735/27982)<1e-12,"observed accuracy");
  assert(Math.abs(im.excludeAllAccuracy-27853/27982)<1e-12&&im.excludeAllRecall===0,"exclude-all control");
  assert(im.accuracyDifferenceVsExcludeAll<0&&im.status==="CONTEXT_ONLY","baseline comparison not error flag");
  assert(Math.abs(im.pabak-(2*26735/27982-1))<1e-12,"PABAK identity");
  assert(imbalanceContext(100,80,75).majorityBaseline===.8,"positive majority");
  assert(imbalanceContext(100,0,100).excludeAllRecall===null,"undefined recall");
  assert(auditRows([{id:"imb",source:"synthetic",locator:"fixture",kind:"imbalanceContext",n:100,positive:101,correct:90}]).results[0].status==="HOLD_INVALID_INPUT","invalid counts hold");
  const g=unknownPrevalenceMatrices(1133,7,{accuracy:"0.9938",sensitivity:"1.0000",precision:"0.9801"});
  assert(g.count===2&&g.positiveCounts.join(",")==="344,345","GPT alternative denominators");
  assert(unknownPrevalenceMatrices(1133,12,{accuracy:"0.9894",sensitivity:"0.9913",precision:"0.9688"}).count===0,"Kimi no solution");
  const ds=unknownPrevalenceMatrices(1133,13,{accuracy:"0.9885",sensitivity:"0.9826",precision:"0.9798"});
  assert(ds.count===1&&ds.examples[0].positive===345&&ds.examples[0].fn===6,"DeepSeek unique matrix");
  assert(unknownPrevalenceMatrices(100,50,{accuracy:"0.50"},{maxEvaluations:10}).status==="HOLD_SEARCH_LIMIT","search hold");
  const many=unknownPrevalenceMatrices(10,0,{accuracy:"1.00"},{maxExamples:1});
  assert(many.count===11&&many.examplesTruncated&&many.positiveCounts.length===11,"complete candidate count despite cap");
  assert(unknownPrevalenceMatrices(4,1,{accuracy:"0.75",sensitivity:"0.00"}).count===1,"zero sensitivity defined");
  let invalidUnknown=false;try{unknownPrevalenceMatrices(10,11,{accuracy:"0.10"})}catch{invalidUnknown=true}
  assert(invalidUnknown,"invalid error count");
  const strat=predictionStratifiedMetrics(144,2572,[74,1,8,67]);
  assert(Math.abs(strat.weighted.sensitivity-.3411885245901639)<1e-12,"weighted sensitivity");
  assert(Math.abs(strat.weighted.f1-.5070422535211268)<1e-12,"weighted F1");
  assert(Math.abs(strat.unweighted.sensitivity-74/82)<1e-12,"sample recall");
  assert(Math.abs(strat.weighted.precision-strat.unweighted.precision)<1e-12&&Math.abs(strat.weighted.npv-strat.unweighted.npv)<1e-12,"within-prediction-stratum metrics invariant");
  assert(Math.abs(Object.values(strat.estimatedCells).reduce((a,b)=>a+b,0)-2716)<1e-10,"estimated cells reconcile");
  const equal=predictionStratifiedMetrics(150,150,[74,1,8,67]);
  assert(Math.abs(equal.weighted.sensitivity-equal.unweighted.sensitivity)<1e-12,"equal sampling fractions");
  assert(auditRows([{id:"strat",source:"synthetic",locator:"fixture",kind:"predictionStratified",populationIncluded:10,populationExcluded:20,cells:[0,0,3,7]}]).results[0].status==="HOLD_INVALID_INPUT","missing stratum held");
  let tooLarge=false;try{predictionStratifiedMetrics(10,20,[11,0,3,7])}catch{tooLarge=true}assert(tooLarge,"sample larger than population held");
  const times=timeSavingBounds(1057,9,31,32,44);
  assert(Math.abs(times.independentBounds[0]-1.0655241935483843)<1e-10,"minimum time savings");
  assert(Math.abs(times.independentBounds[1]-93.42171717171718)<1e-10,"maximum time savings");
  assert(times.matchedFast>times.independentBounds[0]&&times.matchedSlow<times.independentBounds[1],"matched extremes not full bounds");
  assert(timeSavingBounds(100,20,20,10,10).independentBounds[0]===-5,"negative savings allowed");
  const err=errorDifference([63,2,0,173],[55,18,8,157]);
  assert(err.extraFN===8&&err.extraFP===16&&err.extraErrors===24,"error decomposition");
  assert(Math.abs(err.accuracyDeficit-24/238)<1e-12&&Math.abs(err.differenceMissesPerAll-8/238)<1e-12,"misses differ from disagreement");
  assert(errorDifference([0,2,0,3],[0,1,0,4]).differenceFalseNegativeRate===null,"empty reference positive class");
  assert(auditRows([{id:"err",source:"synthetic",locator:"fixture",kind:"errorDifference",baseline:[63,2,0,173],comparison:[54,18,8,158]}]).results[0].status==="HOLD_INVALID_INPUT","unmatched reference classes");
  let invalidSpeed=false;try{timeSavingBounds(100,30,20,10,20)}catch{invalidSpeed=true}
  assert(invalidSpeed,"invalid speed held");
  const txt=correctValueRecovery(236,6,37);
  assert(Math.abs(txt.recoveryBounds[0]-236/279)<1e-12&&Math.abs(txt.recoveryBounds[1]-236/242)<1e-12,"text recovery bounds");
  const tbl=correctValueRecovery(201,117,132);
  assert(Math.abs(tbl.recoveryBounds[0]-201/450)<1e-12&&Math.abs(tbl.recoveryBounds[1]-201/318)<1e-12,"table recovery bounds");
  const exact=correctValueRecovery(10,2,5,{substitutionsMin:3,substitutionsMax:3});
  assert(exact.recoveryBounds.every(x=>Math.abs(x-10/15)<1e-12),"known substitution count");
  assert(correctValueRecovery(10,2,0).recoveryBounds.every(x=>Math.abs(x-10/12)<1e-12),"no incorrect outputs");
  assert(correctValueRecovery(0,0,0).status==="HOLD_UNDEFINED","empty reference");
  assert(correctValueRecovery(0,0,5).undefinedPossible&&correctValueRecovery(0,0,5).recoveryBounds.every(x=>x===0),"conditional zero recovery");
  let invalidSub=false;try{correctValueRecovery(10,2,5,{substitutionsMax:6})}catch{invalidSub=true}
  assert(invalidSub,"invalid substitution bounds");
  assert(auditRows([{id:"rec",source:"synthetic",locator:"fixture",kind:"correctValueRecovery",correct:10,omitted:2,incorrect:5}]).results[0].status==="CONTEXT_ONLY","batch route");
  const workloadStages=[{name:"calibration",records:471,reviewers:3},{name:"discordant",records:396,reviewers:1},{name:"expert",records:120,reviewers:1}];
  const wr=reviewerWorkload(2514,2,workloadStages);
  assert(wr.actual===1929&&wr.baseline===5028,"three reviewer assignments");
  assert(Math.abs(wr.reduction-.6163484486873508)<1e-12,"adjusted workload");
  assert(reviewerWorkload(2514,2,[{...workloadStages[0],reviewers:2},...workloadStages.slice(1)]).actual===1458,"published workload scenario");
  assert(reviewerWorkload(10,1,[{name:"double",records:10,reviewers:2}]).reduction===-1,"negative workload saving");
  const agreeFixture=binaryAgreement([10,40,0,50]);
  assert(Math.abs(agreeFixture.cohenKappa-.2)<1e-12,"kappa separate marginals");
  assert(Math.abs(agreeFixture.nominalKrippendorffAlpha-(1-.4/(.42*200/199)))<1e-12,"alpha pooled finite correction");
  assert(binaryAgreement([10,0,0,10]).cohenKappa===1&&binaryAgreement([10,0,0,10]).nominalKrippendorffAlpha===1,"perfect agreement");
  assert(binaryAgreement([0,0,0,10]).cohenKappa===null&&binaryAgreement([0,0,0,10]).nominalKrippendorffAlpha===null,"constant agreement undefined");
  assert(auditRows([{id:"agr",source:"synthetic",locator:"fixture",kind:"binaryAgreement",cells:[0,-1,0,10]}]).results[0].status==="HOLD_INVALID_INPUT","invalid paired counts");
  const mcn=pairedMcNemarBounds(32,26,32);
  assert(mcn.possiblePairings===1&&mcn.exactPBounds.every(x=>Math.abs(x-.03125)<1e-12),"fixed discordances");
  const mcn2=pairedMcNemarBounds(100,86,63);
  assert(mcn2.discordanceBounds.join(",")==="23,51"&&mcn2.exactPBounds[1]<.01,"specificity bounds");
  assert(Math.abs(exactMcNemar(1,4)-.375)<1e-12,"exact binomial control");
  assert(exactMcNemar(0,0)===1&&exactMcNemar(6,6)===1,"no directional discordance");
  assert(pairedMcNemarBounds(3000,2000,2500).status==="HOLD_SEARCH_LIMIT","large cohort hold");
  assert(auditRows([{id:"pair",source:"synthetic",locator:"fixture",kind:"pairedMcNemar",n:20,a:21,b:10}]).results[0].status==="HOLD_INVALID_INPUT","invalid marginals held");
  const refStrat=referenceStratifiedMetrics(21,1165,[20,34,1,66]);
  assert(Math.abs(refStrat.unweighted.accuracy-86/121)<1e-12,"sample accuracy");
  assert(Math.abs(refStrat.weighted.accuracy-(20+1165*.66)/1186)<1e-12,"population weighted accuracy");
  assert(Math.abs(refStrat.weighted.sensitivity-refStrat.unweighted.sensitivity)<1e-12&&Math.abs(refStrat.weighted.specificity-refStrat.unweighted.specificity)<1e-12,"reference class rates invariant");
  assert(refStrat.weighted.precision<refStrat.unweighted.precision,"enriched sample precision");
  assert(Math.abs(Object.values(refStrat.estimatedCells).reduce((a,b)=>a+b,0)-1186)<1e-10,"weighted total");
  assert(referenceStratifiedMetrics(21,100,[20,34,1,66]).weighted.accuracy===refStrat.unweighted.accuracy,"census control");
  assert(auditRows([{id:"ref",source:"synthetic",locator:"fixture",kind:"referenceStratified",populationPositive:21,populationNegative:1165,cells:[0,34,0,66]}]).results[0].status==="HOLD_INVALID_INPUT","empty positive stratum held");
  assert(auditRows([{id:"ref",source:"synthetic",locator:"fixture",kind:"referenceStratified",populationPositive:20,populationNegative:1165,cells:[20,34,1,66]}]).results[0].status==="HOLD_INVALID_INPUT","sample exceeds population");
  const fixed=lockedThresholdMetrics([{id:"a",labels:[1,0,1,0],scores:[.9,.5,.4,.2]},{id:"b",labels:[0,0],scores:[.6,.1]}],.5);
  assert(fixed.pooledCells.join(",")==="1,2,1,2","fixed threshold including ties");
  assert(fixed.pooledMetrics.sensitivity===.5&&fixed.pooledMetrics.specificity===.5,"pooled holdout metrics");
  assert(fixed.perReview[1].metrics.sensitivity===null,"no-positive review retained");
  assert(lockedThresholdMetrics([{id:"a",labels:[1,0],scores:[.9,.1]}],.5).pooledCells.join(",")==="1,0,0,1","valid input control");
  const malformed=(labels,scores)=>auditRows([{id:"lock",source:"synthetic",locator:"fixture",kind:"lockedThreshold",reviews:[{id:"r",labels,scores}],threshold:.5}]).results[0].status;
  assert(malformed([1,2],[.9,.1])==="HOLD_INVALID_INPUT","nonbinary label rejected");
  assert(malformed([1,0],[NaN,.1])==="HOLD_INVALID_INPUT","nonfinite score rejected");
  assert(malformed([1,0],[null,.1])==="HOLD_INVALID_INPUT","JSON null score rejected");
  assert(malformed([1,0],[.9])==="HOLD_INVALID_INPUT","shape mismatch rejected");
  assert(malformed([[1],[0]],[[.9],[.1]])==="HOLD_INVALID_INPUT","nested arrays rejected");
  let duplicateReview=false;try{lockedThresholdMetrics([{id:"a",labels:[1],scores:[1]},{id:"a",labels:[0],scores:[0]}],.5)}catch{duplicateReview=true}
  assert(duplicateReview,"duplicate review rejected");
  const coverageRef=[{id:"a",label:1},{id:"b",label:1},{id:"c",label:0}];
  const coveragePred=[{id:"a",decision:"include"},{id:"c",decision:"exclude"}];
  const cov=screeningCoverage(coverageRef,coveragePred);
  assert(cov.conditionalMetrics.sensitivity===1&&cov.automaticPositiveRecovery===.5,"conditional versus automatic recovery");
  assert(cov.positiveCoverage===.5&&cov.coverage===2/3,"reference coverage");
  assert(cov.unresolved.missing[1]===1&&cov.retainedOrRoutedPositiveFraction===1,"missing positive routing conditional");
  assert(cov.correctAutoExclusionFraction===1/3,"full-corpus workload denominator");
  const abst=screeningCoverage(coverageRef,[...coveragePred,{id:"b",decision:"abstain"}]);
  assert(abst.unresolved.abstain[1]===1&&abst.unresolved.missing[1]===0,"abstention distinct");
  const full=screeningCoverage(coverageRef,[...coveragePred,{id:"b",decision:"exclude"}]);
  assert(full.conditionalMetrics.sensitivity===.5&&full.automaticPositiveRecovery===.5&&full.retainedOrRoutedPositiveFraction===.5,"actual false negative");
  assert(screeningCoverage(coverageRef,[...coveragePred,{id:"other",decision:"include"}]).extraIds.join(",")==="other","unmatched predictions logged");
  assert(auditRows([{id:"cov",source:"synthetic",locator:"fixture",kind:"screeningCoverage",reference:coverageRef,predictions:[...coveragePred,coveragePred[0]]}]).results[0].status==="HOLD_INVALID_INPUT","duplicate predictions held");
  assert(auditRows([{id:"cov",source:"synthetic",locator:"fixture",kind:"screeningCoverage",reference:[{id:"a",label:2}],predictions:[]}]).results[0].status==="HOLD_INVALID_INPUT","invalid reference held");
  assert(screeningCoverage([{id:"a",label:0}],[]).positiveCoverage===null,"undefined positive coverage");
  const dedupAudit=dedupWorkload(3837,335,766);
  assert(dedupAudit.unique===3502,"deduplicated denominator");
  assert(Math.abs(dedupAudit.rawDenominatorSaving-.8003648683867605)<1e-12,"raw denominator scenario");
  assert(Math.abs(dedupAudit.deduplicatedDenominatorSaving-.781267846944603)<1e-12,"matched denominator scenario");
  assert(dedupAudit.difference>0&&dedupAudit.status==="CONTEXT_ONLY","context not defect flag");
  assert(dedupWorkload(100,0,20).difference===0,"no duplicates control");
  assert(dedupWorkload(100,20,90).deduplicatedDenominatorSaving===null,"incompatible screened count withheld");
  assert(dedupWorkload(100,20,80).deduplicatedDenominatorSaving===0,"all unique screened");
  assert(auditRows([{id:"dedup",source:"synthetic",locator:"fixture",kind:"dedupWorkload",retrieved:100,duplicates:101,screened:10}]).results[0].status==="HOLD_INVALID_INPUT","invalid denominator held");
  return {passed:128};
}
export {auditRows,setOverlap,complementCheck,metricDefinitionCheck,extractionMetrics,macroF1Bounds,sequentialMetrics,zeroMissUpper,imbalanceContext,unknownPrevalenceMatrices,predictionStratifiedMetrics,timeSavingBounds,errorDifference,correctValueRecovery,reviewerWorkload,binaryAgreement,exactMcNemar,pairedMcNemarBounds,referenceStratifiedMetrics,lockedThresholdMetrics,screeningCoverage,dedupWorkload,selfTest};
