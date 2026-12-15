function adjudicate(item,row,reviewers,who,outcome,reason,at){
 if(typeof who!=="string"||who.trim().replace(/\s+/g," ").length<3||who.length>100)throw Error("Named adjudicator required");
 who=who.trim().replace(/\s+/g," ");
 if(reviewers.some(x=>x.trim().replace(/\s+/g," ").toLowerCase()===who.toLowerCase()))throw Error("Adjudicator must be distinct from both reviewers");
 if(!row||row.id!==item.id||row.status==="waiting"||row.records.length!==2||row.records.some(x=>!x))throw Error("Both independent decisions required");
 if(!["retain-proposal","request-new-evidence","unresolved"].includes(outcome))throw Error("Invalid resolution");
 if(outcome==="retain-proposal"&&(item.proposal==="Unresolved"||/third-party|secondary source/i.test(item.sourceType)))throw Error("Unresolved or secondary-only evidence cannot be cleared");
 if(typeof reason!=="string"||reason.trim().length<10||reason.length>3000)throw Error("Give a specific rationale (10–3000 characters)");
 if(typeof at!=="string"||!Number.isFinite(Date.parse(at))||new Date(at).toISOString()!==at)throw Error("Invalid UTC time");
 return {id:item.id,adjudicator:who,outcome,reason:reason.trim(),at,sourceSnapshot:row.records[0].snapshot,reviewDecisions:row.records,finalEligibility:null,analysisAuthorized:false};
}
// Synthetic regression checks, no actual reviewer data
const item={id:"x",proposal:"Supported",sourceType:"primary protocol"}, row={id:"x",status:"adjudication-required",records:[{snapshot:"x"},{snapshot:"x"}]}, reviewers=["A Reviewer","B Reviewer"], t="2026-12-15T03:38:00.000Z";
let passed=0;const test=(label,fn)=>{if(!fn())throw Error(label);passed++};const rejects=(fn)=>{try{fn();return false}catch{return true}};
const run=(i=item,r=row,w="C Reviewer",o="retain-proposal",reason="Primary source rationale",at=t)=>adjudicate(i,r,reviewers,w,o,reason,at);
test("valid",()=>run().outcome==="retain-proposal");test("no final clearance",()=>run().finalEligibility===null&&!run().analysisAuthorized);test("distinct identity",()=>rejects(()=>run(item,row," a   reviewer ")));test("waiting",()=>rejects(()=>run(item,{...row,status:"waiting"})));test("missing record",()=>rejects(()=>run(item,{...row,records:[null,row.records[1]]})));test("unresolved cannot clear",()=>rejects(()=>run({...item,proposal:"Unresolved"})));test("secondary cannot clear",()=>rejects(()=>run({...item,sourceType:"secondary source"})));test("third party cannot clear",()=>rejects(()=>run({...item,sourceType:"third-party registry mirror"})));test("unresolved allowed",()=>run({...item,proposal:"Unresolved"},row,"C Reviewer","unresolved").outcome==="unresolved");test("short rationale",()=>rejects(()=>run(item,row,"C Reviewer","retain-proposal","brief")));test("invalid date",()=>rejects(()=>run(item,row,"C Reviewer","retain-proposal","Valid rationale","wrong")));test("invalid outcome",()=>rejects(()=>run(item,row,"C Reviewer","include-trial")));console.log(passed+" synthetic checks passed");
