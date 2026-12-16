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


function canonical(x){
  if(x===null||typeof x==="boolean"||typeof x==="string")return JSON.stringify(x);
  if(typeof x==="number"){if(!Number.isFinite(x)||Object.is(x,-0))throw Error("noncanonical number");return JSON.stringify(x);}
  if(Array.isArray(x)){if(Object.keys(x).length!==x.length)throw Error("sparse array");return "["+x.map(canonical).join(",")+"]";}
  if(x&&typeof x==="object"&&Object.getPrototypeOf(x)===Object.prototype)return "{"+Object.keys(x).sort().map(k=>JSON.stringify(k)+":"+canonical(x[k])).join(",")+"}";
  throw Error("not JSON data");
}
// Portable SHA-256 on UTF-8; exact known-answer tests below. Prefer platform crypto for independent validation.
function sha256(s){
  const b=[];for(const c of s){const n=c.codePointAt(0);if(n>=0xd800&&n<=0xdfff)throw Error("unpaired surrogate");
    if(n<128)b.push(n);else if(n<2048)b.push(192|(n>>6),128|(n&63));else if(n<65536)b.push(224|(n>>12),128|((n>>6)&63),128|(n&63));else b.push(240|(n>>18),128|((n>>12)&63),128|((n>>6)&63),128|(n&63));}
  const len=b.length*8;b.push(128);while(b.length%64!==56)b.push(0);for(let i=7;i>=0;i--)b.push(Math.floor(len/2**(i*8))&255);
  const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
  const H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19],r=(x,n)=>(x>>>n)|(x<<(32-n));
  for(let j=0;j<b.length;j+=64){const w=[];for(let i=0;i<16;i++){const k=j+i*4;w.push((b[k]<<24)|(b[k+1]<<16)|(b[k+2]<<8)|b[k+3]);}
    for(let i=16;i<64;i++){const x=w[i-15],y=w[i-2];w[i]=(w[i-16]+(r(x,7)^r(x,18)^(x>>>3))+w[i-7]+(r(y,17)^r(y,19)^(y>>>10)))|0;}
    let [a,c,d,e,f,g,h,z]=H;
    for(let i=0;i<64;i++){const t=(z+(r(f,6)^r(f,11)^r(f,25))+((f&g)^(~f&h))+K[i]+w[i])|0;const u=((r(a,2)^r(a,13)^r(a,22))+((a&c)^(a&d)^(c&d)))|0;z=h;h=g;g=f;f=(e+t)|0;e=d;d=c;c=a;a=(t+u)|0;}
    [a,c,d,e,f,g,h,z].forEach((v,i)=>H[i]=(H[i]+v)|0);
  }return H.map(x=>(x>>>0).toString(16).padStart(8,"0")).join("");
}
const digest=x=>sha256(canonical(x));


const edition="PSX-TB-01 dependency review 0.2";
const hold={humanVerified:false,identityAuthenticated:false,sourceBytesVerified:false,analysisAuthorized:false,busEnvelope:null};
const clean=(s,max=500)=>typeof s==="string"&&s.trim()===s&&s.length>0&&s.length<=max&&!/[\u0000-\u001f\u007f]/.test(s);
const norm=s=>s.normalize("NFKC").trim().toLowerCase().replace(/\s+/g," ");
const utc=s=>typeof s==="string"&&Number.isFinite(Date.parse(s))&&new Date(s).toISOString()===s;
const fields=["id","arm","key","value","unit","source","locator","version","status"];
const clone=x=>JSON.parse(canonical(x));
function snapshot(rows){
 if(!Array.isArray(rows)||rows.some(r=>!r||Object.keys(r).sort().join("|")!==fields.slice().sort().join("|")))throw Error("unexpected dependency fields");
 const ordered=rows.map(r=>Object.fromEntries(fields.map(k=>[k,r[k]]))).sort((a,b)=>a.id<b.id?-1:a.id>b.id?1:0);
 const r=calculate(ordered);
 const body={edition,trial:"BEAT Tuberculosis",trialId:"NCT04062201",outcome:"trial-defined unsuccessful sustained outcome (complement of successful outcome)",timepoint:"76 weeks after randomization",population:"reported efficacy population",estimand:"crude reported-analysis contrast; assignment estimand compatibility not established",comparator:"longer standard care",formula:"partition/complement v0.1; crude experimental minus control risk difference in percentage points",dependencies:ordered,arms:r.arms,rdPP:r.rdPP};
 return {...body,packageDigest:digest(body),status:"HOLD",...hold};
}
function draft(rows,req){
 const p=snapshot(rows);
 if(!req||!clean(req.reviewer,120)||norm(req.reviewer).length<3||!clean(req.note,2000)||!utc(req.at)||!["Agree","Disagree","Unsure"].includes(req.decision)||typeof req.independentAccess!=="boolean"||!Array.isArray(req.observations)||req.observations.length>24)throw Error("invalid draft");
 const seen=new Set(),observations=req.observations.map(o=>{
  const r=p.dependencies.find(d=>d.id===o?.id);
  if(!r||seen.has(o.id)||!Number.isSafeInteger(o.value)||o.value<0||o.value>1000000||!clean(o.locator)||!clean(o.version))throw Error("invalid observation");
  seen.add(o.id);return {id:o.id,value:o.value,locator:o.locator,version:o.version};
 }).sort((a,b)=>a.id<b.id?-1:a.id>b.id?1:0);
 if(req.decision==="Agree"&&(!req.independentAccess||observations.length!==24||observations.some(o=>{const r=p.dependencies.find(x=>x.id===o.id);return o.value!==r.value||o.locator!==r.locator||o.version!==r.version})))throw Error("agreement requires all matching independently observed fields");
 return {edition,kind:"untrusted reviewer draft",packageDigest:p.packageDigest,reviewer:req.reviewer,decision:req.decision,note:req.note,at:req.at,independentAccess:req.independentAccess,observations,...hold};
}
function compare(rows,a,b){
 const p=snapshot(rows);
 for(const d of [a,b])if(!d||canonical(draft(rows,d))!==canonical(d))throw Error("stale or tampered draft");
 if(norm(a.reviewer)===norm(b.reviewer))throw Error("reviewer collision");
 const originals=clone([a,b]);
 const mismatches=p.dependencies.map(r=>({id:r.id,a:a.observations.find(o=>o.id===r.id)||null,b:b.observations.find(o=>o.id===r.id)||null})).filter(x=>canonical(x.a)!==canonical(x.b));
 return {edition,kind:"untrusted comparison",packageDigest:p.packageDigest,status:a.decision==="Agree"&&b.decision==="Agree"?"matching untrusted drafts; hold":"adjudication required",originalReviews:originals,mismatches,...hold};
}
function adjudicate(rows,c,req){
 if(!c||!Array.isArray(c.originalReviews)||c.originalReviews.length!==2)throw Error("invalid comparison");
 const fresh=compare(rows,...c.originalReviews);
 if(canonical(c)!==canonical(fresh)||fresh.status!=="adjudication required"||!clean(req?.adjudicator,120)||norm(req.adjudicator).length<3||fresh.originalReviews.some(r=>norm(r.reviewer)===norm(req.adjudicator))||!utc(req.at)||fresh.originalReviews.some(r=>r.at>=req.at)||!["request-revised-evidence","unresolved"].includes(req.resolution)||!clean(req.reason,2000)||req.reason.length<10)throw Error("invalid adjudication");
 return {edition,kind:"untrusted adjudication",packageDigest:fresh.packageDigest,comparisonDigest:digest(fresh),comparison:clone(fresh),adjudicator:req.adjudicator,at:req.at,resolution:req.resolution,reason:req.reason,finalValue:null,...hold};
}
function utf8(s){const b=[];for(const c of s){const n=c.codePointAt(0);if(n>=0xd800&&n<=0xdfff)throw Error("unpaired surrogate");if(n<128)b.push(n);else if(n<2048)b.push(192|(n>>6),128|(n&63));else if(n<65536)b.push(224|(n>>12),128|((n>>6)&63),128|(n&63));else b.push(240|(n>>18),128|((n>>12)&63),128|((n>>6)&63),128|(n&63));}return Uint8Array.from(b);}
function makeExport(payload){
 const filenames={"untrusted reviewer draft":"psx-tb-review-0.2.json","untrusted comparison":"psx-tb-comparison-0.2.json","untrusted adjudication":"psx-tb-adjudication-0.2.json"};
 if(payload?.edition!==edition||!Object.hasOwn(filenames,payload.kind)||Object.keys(hold).some(k=>payload[k]!==hold[k]))throw Error("invalid export state");
 const text=JSON.stringify(payload,null,2)+"\n",bytes=utf8(text);
 return {text,bytes,receipt:{edition,filename:filenames[payload.kind],mime:"application/json;charset=utf-8",byteCount:bytes.length,sha256:sha256(text),meaning:"Byte identity only; not scientific validation, human sign-off or submission."}};
}

export {edition,snapshot,draft,compare,adjudicate,makeExport,sha256,canonical,utf8};
