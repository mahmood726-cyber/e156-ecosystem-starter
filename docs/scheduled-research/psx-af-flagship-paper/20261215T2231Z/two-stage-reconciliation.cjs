'use strict';
// Draft; no human approval or release. Node.js standard library. No network.
function reconcile(first,second,manifest,hash) {
 const fail=m=>{throw Error(m)}, eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b), norm=n=>n.normalize("NFKC").toLowerCase().trim().replace(/\s+/g," "), name=n=>typeof n==="string"&&n===n.trim()&&n.length>=3&&n.length<=160&&!/[\u0000-\u001f]/.test(n), utc=t=>typeof t==="string"&&Number.isFinite(Date.parse(t))&&new Date(t).toISOString()===t, str=(v,n)=>typeof v==="string"&&v.trim()&&v.length<=n;
 const {firstPin,secondPin,firstRecords,secondRecords}=manifest;
 if(!firstPin||!secondPin||firstPin.protocol!==secondPin.protocol||firstPin.protocolBlob!==secondPin.protocolBlob||firstPin.candidateLedgerBlob!==secondPin.ledgerBlob||!Array.isArray(firstRecords)||!Array.isArray(secondRecords))fail("Incompatible manifest");
 const makeMap=(rs,pin)=>{const m=new Map();for(const r of rs){if(!str(r.id,200)||m.has(r.id))fail("Duplicate or invalid candidate");m.set(r.id,hash({pin,record:r}));}return m};
 const fm=makeMap(firstRecords,firstPin),sm=makeMap(secondRecords,secondPin);
 if(fm.size!==sm.size||[...fm.keys()].some(k=>!sm.has(k)))fail("Candidate sets differ");
 function check(e,stage){
  const initial=stage===1,pin=initial?firstPin:secondPin,map=initial?fm:sm,s=initial?e?.payload:e;
  if(initial&&(!e||e.sha256!==hash(s)))fail("First-pass envelope digest mismatch");
  if(!s||s.schema!==(initial?"psx-af-first-pass-v0.1":"psx-af-screening-review-v0.1")||s.release!==false||!name(s.reviewer)||!eq(s.pin,pin)||!Array.isArray(s.history)||s.history.length>5000)fail("Invalid or stale session");
  let last="";const latest=new Map();
  for(const [i,d] of s.history.entries()){
   if(!d||d.seq!==i+1||d.reviewer!==s.reviewer||!map.has(d.id)||d.digest!==map.get(d.id)||!utc(d.utc)||d.utc<last||!["Include","Exclude","Unclear"].includes(d.decision)||!str(d.reason,4000)||d.release!==false)fail("Invalid history entry "+(i+1));
   if(initial){if(typeof d.inspected!=="boolean"||!str(d.locator,1000)||(d.decision!=="Unclear"&&!d.inspected))fail("First-pass source check invalid");}
   else if(typeof d.originalChecked!=="boolean"||!["Agree","Disagree","Unsure"].includes(d.proposition)||((d.decision!=="Unclear"||d.proposition!=="Unsure")&&!d.originalChecked))fail("Second-stage source check invalid");
   latest.set(d.id,d);last=d.utc;
  }return {s,latest};
 }
 if(!Array.isArray(first)||first.length!==2||!Array.isArray(second)||second.length!==2)fail("Require two separate exports per stage");
 const a=first.map(e=>check(e,1)), b=second.map(e=>check(e,2));
 if(norm(a[0].s.reviewer)===norm(a[1].s.reviewer))fail("Duplicate reviewer identities");
 const paired=a.map(x=>{const match=b.filter(y=>norm(y.s.reviewer)===norm(x.s.reviewer));if(match.length!==1)fail("Stage reviewer mismatch");return match[0]});
 const rows=[...fm.keys()].map(id=>{
  const initial=a.map(x=>x.latest.get(id)||null), reviewed=paired.map(x=>x.latest.get(id)||null);
  const complete=[...initial,...reviewed].every(Boolean);
  const chronological=complete&&reviewed.every((d,i)=>d.utc>=initial[i].utc);
  const allDefinite=complete&&[...initial,...reviewed].every(d=>d.decision!=="Unclear")&&reviewed.every(d=>d.proposition!=="Unsure");
  const concordant=allDefinite&&[...initial,...reviewed].every(d=>d.decision===initial[0].decision)&&reviewed[0].proposition===reviewed[1].proposition;
  return {id,initial,reviewed,status:!complete?"Pending":!chronological?"Chronology conflict":concordant?"Concordant proposal; source hold remains":"Adjudication required",release:false};
 });
 return {schema:"psx-two-stage-reconciliation-v0.1",manifest,first,second,rows,authentication:"none; self-attested exports, hashes not signatures",release:false};
}
function appendAdjudication(result,history,entry,hash){
 if(!result||result.release!==false||!Array.isArray(history)||!entry||entry.release!==false)throw Error("Invalid adjudication");
 const norm=n=>n.normalize("NFKC").toLowerCase().trim().replace(/\s+/g," "), reviewers=result.first.map(x=>norm(x.payload.reviewer)), row=result.rows.find(x=>x.id===entry.id);
 if(!row||row.status!=="Adjudication required"||typeof entry.reviewer!=="string"||entry.reviewer!==entry.reviewer.trim()||entry.reviewer.length<3||entry.reviewer.length>160||/[\u0000-\u001f]/.test(entry.reviewer)||reviewers.includes(norm(entry.reviewer))||!["Include","Exclude","Unclear"].includes(entry.decision)||typeof entry.reason!=="string"||!entry.reason.trim()||entry.reason.length>4000||typeof entry.locator!=="string"||!entry.locator.trim()||entry.locator.length>1000||typeof entry.inspected!=="boolean"||(entry.decision!=="Unclear"&&!entry.inspected)||typeof entry.utc!=="string"||!Number.isFinite(Date.parse(entry.utc))||new Date(entry.utc).toISOString()!==entry.utc||entry.utc<[...row.initial,...row.reviewed].map(d=>d.utc).sort().at(-1))throw Error("Invalid third reviewer proposal");
 // Rebuild the chain; never trust a caller-supplied prior hash or sequence.
 const binding=hash(result);let prev=null;
 for(const [i,h] of history.entries()){const {digest,...body}=h;if(body.seq!==i+1||body.previous!==prev||body.reconciliation!==binding||digest!==hash(body)||body.release!==false||h.utc>entry.utc)throw Error("Invalid adjudication history");prev=digest}
 const body={id:entry.id,reviewer:entry.reviewer,decision:entry.decision,reason:entry.reason,locator:entry.locator,inspected:entry.inspected,utc:entry.utc,release:false,seq:history.length+1,previous:prev,reconciliation:binding};
 return [...history,{...body,digest:hash(body)}];
}
const sha256=o=>require('node:crypto').createHash('sha256').update(JSON.stringify(o),'utf8').digest('hex');
module.exports={reconcile:(a,b,m)=>reconcile(a,b,m,sha256),appendAdjudication:(r,h,e)=>appendAdjudication(r,h,e,sha256),sha256};
