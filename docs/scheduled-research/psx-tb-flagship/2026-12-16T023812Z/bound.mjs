import {parseToken} from "./gate.mjs";
import {identity,preflight} from "./sidecar.mjs";
import {canonical,digest} from "./hash.mjs";
export const edition="psx-tb-bound-0.1";
const roles=["experimentalEvents","experimentalTotal","controlEvents","controlTotal"];
const clean=s=>typeof s==="string"&&s.trim()===s&&s.length>0&&s.length<=500&&!/[\u0000-\u001f]/.test(s);
const norm=s=>s.normalize("NFKC").trim().toLowerCase().replace(/\s+/g," ");
const utc=s=>typeof s==="string"&&Number.isFinite(Date.parse(s))&&new Date(s).toISOString()===s;
const fail=s=>{throw Error(s)};
const copy=x=>JSON.parse(canonical(x));
const holds={clinicalEligible:false,analysisAuthorized:false,busEnvelope:null,identityAuthenticated:false,sourceBytesVerified:false};
export function prepare(row){
 if(!identity(row)||!["sourceId","sourceVersion","locator","sourceUrl","sourceScope"].every(k=>clean(row[k]))||!/^https:\/\//.test(row.sourceUrl)||!["publisher-table","registry-structured","abstract-only"].includes(row.sourceScope)||!Array.isArray(row.tokens)||row.tokens.length!==4)fail("invalid source identity");
 const parsed=row.tokens.map((t,i)=>{
  if(!t||t.role!==roles[i]||!clean(t.locator))fail("wrong field role or locator");
  const p=parseToken(t.raw,t.format,"count");
  if(p.status!=="parsed")fail("invalid raw token");
  return {role:t.role,locator:t.locator,raw:p.raw,format:p.format,value:p.value};
 });
 const cells=parsed.map(p=>p.value);
 if(!Array.isArray(row.cells)||canonical(cells)!==canonical(row.cells)||cells[1]===0||cells[3]===0||cells[0]>cells[1]||cells[2]>cells[3])fail("raw/derived mismatch or invalid denominator");
 const key=identity(row), source={id:row.sourceId,version:row.sourceVersion,url:row.sourceUrl,locator:row.locator,scope:row.sourceScope};
 // Only allowlisted fields are carried; no user approval flags or unrelated metadata.
 const body={edition,key,source,parsed,cells};
 return {...body,packageDigest:digest(body),...holds};
}
export function stage(rows){
 if(!Array.isArray(rows)||rows.length>500)fail("invalid batch");
 const p=rows.map(prepare), check=preflight(rows);
 return {edition,packages:p,preflight:check,status:"HOLD",...holds};
}
export function draft(row,request){
 const p=prepare(row),{reviewer,decision,at,note,observations,independentAccess}=request;
 if(!clean(reviewer)||norm(reviewer).length<3||!utc(at)||!clean(note)||!["Agree","Disagree","Unsure"].includes(decision)||!Array.isArray(observations)||typeof independentAccess!=="boolean")fail("invalid draft");
 const observed=observations.map((o,i)=>{
  if(i>=4||!o||o.role!==roles[i]||!clean(o.locator))fail("invalid observation role");
  const parsed=parseToken(o.raw,o.format,"count");
  if(parsed.status!=="parsed")fail("invalid observation token");
  return {role:o.role,locator:o.locator,raw:parsed.raw,format:parsed.format,value:parsed.value};
 });
 if(decision==="Agree"&&(!independentAccess||observed.length!==4||observed.some((o,i)=>o.value!==p.cells[i]||o.locator!==p.parsed[i].locator)))fail("agreement needs independent matching observations");
 return {edition,packageDigest:p.packageDigest,sourceScope:p.source.scope,reviewer,decision,at,note,observations:observed,independentAccess,...holds};
}
export function compare(row,a,b){
 const p=prepare(row);
 for(const d of [a,b]){
  if(!d||canonical(draft(row,d))!==canonical(d))fail("stale or tampered draft");
 }
 if(norm(a.reviewer)===norm(b.reviewer))fail("reviewer collision");
 const status=[a,b].every(d=>d.decision==="Agree")?"matching untrusted drafts; hold":"adjudication required";
 return {edition,packageDigest:p.packageDigest,status,originalReviews:copy([a,b]),...holds};
}
export function adjudicate(row,comparison,req){
 const fresh=compare(row,...comparison.originalReviews);
 if(canonical(fresh)!==canonical(comparison)||fresh.status!=="adjudication required")fail("invalid comparison");
 if(!clean(req.adjudicator)||norm(req.adjudicator).length<3||fresh.originalReviews.some(r=>norm(r.reviewer)===norm(req.adjudicator))||!utc(req.at)||fresh.originalReviews.some(r=>r.at>=req.at)||!["request-revised-evidence","unresolved"].includes(req.resolution)||!clean(req.reason)||req.reason.length<10)fail("invalid adjudication");
 return {edition,packageDigest:fresh.packageDigest,comparisonDigest:digest(fresh),adjudicator:req.adjudicator,at:req.at,resolution:req.resolution,reason:req.reason,originalReviews:copy(fresh.originalReviews),finalValue:null,...holds};
}
