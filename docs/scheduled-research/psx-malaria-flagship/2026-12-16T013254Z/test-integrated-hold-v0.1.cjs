"use strict";
// Synthetic mutations only; real ledger used read-only as a pinned HOLD fixture.
function run(diagnose,ledger,pin){
 const results=[];
 const check=(name,fn)=>{try{if(!fn())throw Error("false");results.push({name,pass:true})}catch(e){results.push({name,pass:false,error:String(e)})}};
 const call=(s,l=ledger)=>diagnose(s,l,pin), reason=(r,t)=>r.issues.some(i=>i.reason.includes(t)), mutate=(id,fn)=>{const l=JSON.parse(JSON.stringify(ledger));fn(l.items.find(i=>i.id===id));return l};
 check("EFF mapped, no transfer",()=>{const a=call(["EFF-overall-final"]);return a.structural_diagnostics_clear&&a.evidence[0].ledger_item_id==="EFF-hr"&&!a.bus_export_allowed&&!a.release_allowed});
 check("INS mapped OR alone still held",()=>{const a=call(["INS-direct-OR"]);return a.structural_diagnostics_clear&&!a.release_allowed});
 check("mixed HR and OR",()=>reason(call(["EFF-overall-final","INS-direct-OR"]),"mixed estimand"));
 check("GATHER HR cannot enter EFFORT pool",()=>{const a=call(["EFF-overall-final","GAT-direct-HR"]);return reason(a,"mixed estimand")&&reason(a,"unsuitable")});
 check("country overlaps trial",()=>reason(call(["EFF-overall-final","EFF-ID-final"]),"overlap"));
 check("preprint comparator rejected",()=>reason(call(["EFF-preprint-high-dose-HR"]),"wrong"));
 check("pooled registration trial overlaps GATHER",()=>reason(call(["GAT-D3-PP-pooled","GAT-direct-HR"]),"overlap"));
 check("phase 2b and phase 3 distinct",()=>!reason(call(["D2-composite","D3-composite"]),"overlap with"));
 check("unknown candidate retained as issue",()=>reason(call(["NEW-COHORT"]),"unmapped"));
 check("empty selection blocked",()=>reason(call([]),"missing selection"));
 check("duplicate selection blocked",()=>reason(call(["EFF-overall-final","EFF-overall-final"]),"duplicate"));
 check("actual ledger CI mismatch",()=>reason(call(["EFF-overall-final"],mutate("EFF-hr",i=>i.structured.level=.95)),"CI level"));
 check("actual ledger direction mismatch",()=>reason(call(["EFF-overall-final"],mutate("EFF-hr",i=>i.structured.contrast="PQ/TQ")),"contrast"));
 check("invalid interval",()=>reason(call(["EFF-overall-final"],mutate("EFF-hr",i=>i.structured.lo=0)),"Invalid mapped ratio"));
 check("wrong mapped cohort",()=>reason(call(["EFF-overall-final"],mutate("EFF-hr",i=>i.trial="D3")),"cohort mismatch"));
 check("forged approval remains held",()=>{const a=call(["EFF-overall-final"],mutate("EFF-hr",i=>{i.analysis_status="APPROVED";i.source_document_sha256="a".repeat(64)}));return reason(a,"Unexpected clinical item state")&&!a.bus_export_allowed});
 check("stale pin throws",()=>{try{diagnose(["EFF-overall-final"],ledger,"0".repeat(40));return false}catch{return true}});
 check("actual ledger 91 held, all source hashes absent",()=>{const a=call(["EFF-overall-final"]);return a.hold_counts.items===91&&a.hold_counts.hold===91&&a.hold_counts.missing_hash===91});
 check("no envelope in diagnostic",()=>!Object.hasOwn(call(["EFF-overall-final"]),"envelope"));
 return results;
}
module.exports={run};
