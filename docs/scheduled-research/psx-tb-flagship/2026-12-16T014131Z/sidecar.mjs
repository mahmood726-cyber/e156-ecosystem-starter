// PSX-TB-01 semantic sidecar edition 0.1. Deliberately no live bus writes.
// Exact identifiers are controlled by project registry, not fuzzy labels.
const edition="psx-tb-semantic-0.1";
const fields=["trialFamily","contrast","outcome","definition","population","estimand","anchor","stratum","strategy","comparator","measure","adjustment","unit"];
const str=x=>typeof x==="string"&&x.length>0&&x.length<=200&&x===x.trim()&&!/[\u0000-\u001f]/.test(x);
function identity(r){
 if(!r||typeof r!=="object"||!fields.every(k=>str(r[k]))||!Number.isInteger(r.week)||r.week<1||r.week>520)return null;
 return JSON.stringify([...fields.map(k=>r[k]),r.week]);
}
function snapshot(r){
 const key=identity(r);
 if(!key||!["sourceId","sourceVersion","locator"].every(k=>str(r[k]))||!Array.isArray(r.cells)||r.cells.length!==4||!r.cells.every(Number.isSafeInteger))return null;
 return JSON.stringify([edition,key,r.sourceId,r.sourceVersion,r.locator,r.cells]);
}
function preflight(rows){
 if(!Array.isArray(rows))throw Error("rows required");
 const ids=rows.map(identity), families=new Map(), counts=new Map();
 for(let i=0;i<rows.length;i++){const r=rows[i],id=ids[i];if(id)counts.set(id,(counts.get(id)||0)+1);if(r&&str(r.trialFamily))families.set(r.trialFamily,(families.get(r.trialFamily)||0)+1)}
 const reference=rows.length?rows[0]:null;
 const output=rows.map((r,i)=>{
 const reasons=[],id=ids[i],snap=snapshot(r);
 if(!id||!snap)reasons.push("invalid identity or source snapshot");
 if(id&&counts.get(id)>1)reasons.push("duplicate result identity");
 if(r&&families.get(r.trialFamily)>1)reasons.push("multiple rows from trial family; shared control/selection unresolved");
 if(!r||r.stratum!=="A"||r.strategy!=="fixed"||r.estimand!=="assignment"||r.measure!=="RR"||r.adjustment!=="unadjusted"||r.unit!=="participants"||r.outcome!=="unfavorable-sustained"||r.anchor!=="randomization"||r.week<72||r.week>84)reasons.push("outside narrow primary candidate profile");
 if(r&&reference&&["outcome","definition","population","estimand","anchor","stratum","strategy","comparator","measure","adjustment","unit","week"].some(k=>r[k]!==reference[k]))reasons.push("semantic mismatch with first row");
 const a=r?.cells; if(!Array.isArray(a)||a.length!==4||!a.every(Number.isSafeInteger)||a.some(v=>v<0)||a[1]<=0||a[3]<=0||a[0]>a[1]||a[2]>a[3])reasons.push("invalid four cells");
 if(Array.isArray(a)&&a.length===4&&(a[0]===0||a[2]===0))reasons.push("zero-event policy requires separate review");
 return {index:i,key:id,snapshot:snap,structuralCandidate:reasons.length===0,reasons,clinicalEligible:false};
 });
 return {edition,schema:"psx-tb-held-sidecar-v1",status:"HOLD",humanStatus:"not independently verified",clinicalEligible:false,busWriteAllowed:false,rows:output};
}
function reviewDraft(row,reviewer,decision,observed){
 const snap=snapshot(row);if(!snap||!str(reviewer)||!["Agree","Disagree","Unsure"].includes(decision)||!Array.isArray(observed)||observed.length!==4||!observed.every(Number.isSafeInteger))throw Error("invalid draft");
 if(decision==="Agree"&&JSON.stringify(observed)!==JSON.stringify(row.cells))throw Error("agreement does not match source cells");
 return {edition,schema:"psx-tb-review-draft-v1",snapshot:snap,reviewer,decision,observed:observed.slice(),humanAuthenticated:false,authorization:false};
}
function compareDrafts(row,a,b){
 const s=snapshot(row),norm=x=>x.normalize("NFKC").trim().toLowerCase().replace(/\s+/g," ");
 if(!s||!a||!b||[a,b].some(x=>x.edition!==edition||x.schema!=="psx-tb-review-draft-v1"||x.snapshot!==s||!str(x.reviewer)||!["Agree","Disagree","Unsure"].includes(x.decision)||!Array.isArray(x.observed)||x.observed.length!==4||!x.observed.every(Number.isSafeInteger)||x.humanAuthenticated!==false||x.authorization!==false))return "invalid";
 if(norm(a.reviewer)===norm(b.reviewer))return "identity collision";
 if([a,b].some(x=>x.decision!=="Agree"||JSON.stringify(x.observed)!==JSON.stringify(row.cells)))return "adjudication required";
 return "matching unauthenticated drafts; hold";
}
export {edition,identity,snapshot,preflight,reviewDraft,compareDrafts};
