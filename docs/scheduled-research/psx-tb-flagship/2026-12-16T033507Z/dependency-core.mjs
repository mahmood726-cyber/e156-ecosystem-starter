function calculate(rows){
 if(!Array.isArray(rows)||rows.length!==24)throw Error("expected 24 dependencies");
 const keys=["success-n","success-total","unsuccessful-eot","unsuccessful-eof","failed-eot","ltfu-eot","death-eot","not-evaluated","recurrence-after-cure","death-after-cure","cured-followup","cured-last-seen"];
 const out={};
 for(const arm of ["experimental","control"]){
  const n=k=>{const id=(k==="success-n"?"B":"B26")+"|"+k+"|"+arm;const a=rows.filter(r=>r.id===id);if(a.length!==1)throw Error("missing or duplicate "+id);const r=a[0];if(r.arm!==arm||r.key!==k||r.unit!=="participants"||r.status!=="AI transcription; human unverified"||r.version!==(k==="success-n"?"final abstract":"final Table 2")||r.source!==(k==="success-n"?"https://pubmed.ncbi.nlm.nih.gov/42341301/":"https://doi.org/10.1056/NEJMoa2503687")||typeof r.locator!=="string"||!r.locator.trim()||!Number.isSafeInteger(r.value)||r.value<0||r.value>1000000)throw Error("invalid dependency "+id);return r.value};
  const v=Object.fromEntries(keys.map(k=>[k,n(k)]));const a=v["unsuccessful-eot"]+v["unsuccessful-eof"],b=v["success-n"]-v["success-total"];
  if(v["success-n"]===0||v["success-total"]!==v["cured-followup"]+v["cured-last-seen"]||v["unsuccessful-eot"]!==v["failed-eot"]+v["ltfu-eot"]+v["death-eot"]+v["not-evaluated"]||v["unsuccessful-eof"]!==v["recurrence-after-cure"]+v["death-after-cure"]||a!==b||b<0)throw Error("partition mismatch "+arm);
  out[arm]={total:v["success-n"],unsuccessful:a,complement:b,componentDeaths:v["death-eot"]+v["death-after-cure"],withdrawals:v["not-evaluated"],lastSeenSuccess:v["cured-last-seen"]};
 }
 return {edition:"PSX-TB-01 dependency review 0.1",status:"HOLD",humanVerified:false,analysisAuthorized:false,busEnvelope:null,arms:out,rdPP:100*(out.experimental.unsuccessful/out.experimental.total-out.control.unsuccessful/out.control.total),dependencies:rows.map(r=>({...r}))};
}
function exportDraft(rows,reviewer,decision,note,at){const result=calculate(rows);if(typeof reviewer!=="string"||reviewer.trim().length<3||!["Agree","Disagree","Unsure"].includes(decision)||typeof note!=="string"||!note.trim()||typeof at!=="string"||!Number.isFinite(Date.parse(at))||new Date(at).toISOString()!==at)throw Error("invalid draft");return {edition:result.edition,kind:"untrusted reviewer draft",reviewer:reviewer.trim(),decision,note,at,sourceSnapshot:result,humanVerified:false,analysisAuthorized:false,busEnvelope:null};}
export {calculate,exportDraft};
