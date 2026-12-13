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
    let result;
    try{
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
      }else if(kind==="overlap"){
        const s=setOverlap(row.n,row.a,row.b,row.intersection);
        result={...s,...match(s.overlap,row.reported)};
      }else throw Error("Unsupported check kind");
    }catch(e){result={status:"HOLD_INVALID_INPUT",reason:String(e.message||e)}}
    return {id,source,locator,kind,assumptions:row.assumptions??"Same cohort, definitions and conventional rounding; verify against source.",input:row,...result};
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
  return {passed:7};
}
export {auditRows,setOverlap,selfTest};
