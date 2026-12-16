"use strict";
// PSX-MAL-01 HOLD-only composition of existing overlap and transfer audits.
// This produces diagnostics, never a clinical bus envelope.
const {preflight}=require("./cohort-overlap-preflight.cjs");
const {inspectClinicalLedger}=require("./transfer-hold.cjs");
const catalog=require("./cohort-overlap-catalog-v0.2.json");
const mapping=Object.freeze({
  "D2-composite": "D2-km",
  "D3-composite": "D3-km",
  "GAT-composite": "GAT-km",
  "GAT-D3-PP-pooled": "GAT-overlap",
  "D2-D3-GAT-safety-pooled": "GAT-safetyoverlap",
  "INS-direct-OR": "INS-or",
  "INS-direct-HR": "INS-hr",
  "EFF-overall-final": "EFF-hr",
  "GAT-direct-HR": "FDA-GAT-directHR"
});
const LEDGER_PIN="5ed77a99864a13d52a6ea0609b9edc3dc026e40b";
function diagnose(selection,ledger,blob){
  if(blob!==LEDGER_PIN)throw Error("Unexpected ledger version; re-audit mapping");
  const hold=inspectClinicalLedger(ledger,blob);
  const overlap=preflight(selection,catalog.rows);
  const issues=overlap.issues.slice(), evidence=[];
  const byId=new Map(ledger.items.map(i=>[i.id,i]));
  for(const id of Array.isArray(selection)?selection:[]){
    if(typeof id!=="string"||!Object.hasOwn(catalog.rows,id))continue;
    const c=catalog.rows[id],key=Object.hasOwn(mapping,id)?mapping[id]:null;
    const item=key?byId.get(key):null;
    if(!item){issues.push({id,reason:"No mapped primary ledger item; supplemental/context evidence only"});continue;}
    if(!c.parents.includes(item.trial))issues.push({id,reason:"Mapped item cohort mismatch"});
    const s=item.structured;
    if(c.scope==="whole"&&c.valid===true){
      if(!s||s.family!==c.measure||s.level!==c.ci_level||s.contrast!=="TQ/PQ")
        issues.push({id,reason:"Mapped effect family, CI level or contrast mismatch"});
      if(!s||![s.effect,s.lo,s.hi].every(x=>Number.isFinite(x)&&x>0)||!(s.lo<=s.effect&&s.effect<=s.hi))
        issues.push({id,reason:"Invalid mapped ratio or interval"});
    }
    if(item.analysis_status!=="HOLD")issues.push({id,reason:"Unexpected clinical item state; not a release mechanism"});
    evidence.push({catalog_id:id,ledger_item_id:key,cohort:item.trial,source_pinned:/^[a-f0-9]{64}$/.test(item.source_document_sha256??"")});
  }
  return {schema:"psx-malaria-integrated-hold-v0.1",ledger_blob:blob,selection:Array.isArray(selection)?selection.slice():null,issues,evidence,hold_counts:hold.counts,blockers:hold.blockers,structural_diagnostics_clear:issues.length===0,release_allowed:false,bus_export_allowed:false,note:"No clinical envelope. Structural clearance does not prove eligibility, comparability, source authenticity or human approval."};
}
module.exports={diagnose};
