"use strict";
// HOLD-only clinical audit + isolated synthetic transfer contract; no release authority.
function inspectClinicalLedger(ledger,blob){
  if(!/^[a-f0-9]{40}$/.test(blob)||ledger.schema!=="psx-malaria-source-ledger-v0.2"||ledger.protocol!=="v1.0"||ledger.protocol_commit!=="fd2a75413090c1fc84503e6073864f13b6356fe5"||!Array.isArray(ledger.items)||!ledger.items.length)throw Error("Unexpected ledger identity/schema");
  const ids=new Set(), byTrial={};
  for(const i of ledger.items){
    if(!i||typeof i.id!=="string"||!i.id||ids.has(i.id)||!["D2","D3","GAT","INS","EFF"].includes(i.trial))throw Error("Invalid item identity; new cohorts require explicit audit update, not exclusion");
    ids.add(i.id);
    const t=byTrial[i.trial]??={items:0,missing_hash:0,hold:0};
    t.items++;
    if(!/^[a-f0-9]{64}$/.test(i.source_document_sha256??""))t.missing_hash++;
    if(i.analysis_status==="HOLD")t.hold++;
  }
  return {schema:"psx-malaria-transfer-hold-v0.1",ledger_blob:blob,protocol:ledger.protocol,counts:{items:ids.size,missing_hash:Object.values(byTrial).reduce((a,b)=>a+b.missing_hash,0),hold:Object.values(byTrial).reduce((a,b)=>a+b.hold,0)},by_trial:byTrial,release_allowed:false,bus_export_allowed:false,blockers:["Formal search incomplete; record/report/study screening unresolved","Protocol not investigator approved","Original source bytes not verified by archive hashes","Independent reviewer and adjudication authority not established","Outcome-specific compatible estimand and model not adjudicated","Clinical independent statistical replication not completed"],note:"This is a fixed HOLD-only audit, not a mechanism for authenticating approval. A future reviewed implementation must replace it; no input flag can enable clinical transfer."};
}

function validateRows(rows,contract){
  const fail=m=>{throw Error(m)};
  const nonempty=x=>typeof x==="string"&&x.trim()===x&&x.length>0;
  const validMeasure=["RR","HR","OR"];
  const required=["outcome","estimand","population","time_window","direction","measure","method"];
  if(!contract||contract.project!=="PSX-MAL-01"||!required.every(k=>nonempty(contract[k]))||!validMeasure.includes(contract.measure)||contract.direction!=="TQ/PQ")fail("Incomplete or unsupported contract");
  if(!Array.isArray(rows)||rows.length<1)fail("No rows");
  const cohorts=new Set(), labels=new Set(), sources=new Set();
  for(const r of rows){
    if(!r||!nonempty(r.cohort)||!nonempty(r.label)||r.project!==contract.project||!required.every(k=>r[k]===contract[k]))fail("Mixed or missing clinical metadata");
    if(cohorts.has(r.cohort)||labels.has(r.label))fail("Duplicate cohort or label");
    cohorts.add(r.cohort);labels.add(r.label);
    if(!Array.isArray(r.source_ids)||!r.source_ids.length||r.source_ids.some(s=>!nonempty(s)||sources.has(s))||new Set(r.source_ids).size!==r.source_ids.length)fail("Missing or shared source IDs");
    r.source_ids.forEach(s=>sources.add(s));
    if(!Number.isFinite(r.est)||!Number.isFinite(r.se)||r.se<=0||!Number.isFinite(r.se*r.se)||r.se*r.se===0)fail("Invalid effect or variance");
    if(!Number.isFinite(r.ci_level)||r.ci_level<=0||r.ci_level>=1)fail("Missing CI level");
    if(r.overlap!==false)fail("Overlapping or unconfirmed cohort");
  }
  return rows.map(r=>({label:r.label,est:r.est,se:r.se,measure:r.measure}));
}

function syntheticEnvelope(rows,contract,bus){
  // Deliberately no clinical release path. The fixture namespace is not a security boundary;
  // no authentic trial data or human decision is accepted by this demonstration.
  if(!Array.isArray(rows)||!rows.every(r=>typeof r?.cohort==="string"&&/^FIXTURE-[0-9]+$/.test(r.cohort)&&r.label===r.cohort&&r.source_ids?.every(s=>/^SYNTHETIC-[0-9]+$/.test(s))))throw Error("Only synthetic fixtures permitted");
  const clean=validateRows(rows,contract);
  const env=bus.buildEnvelope(clean);
  if(env._schema!=="ma-studies-v1"||env.studies.length!==clean.length)throw Error("Bus normalization lost a row");
  const consistency=bus.measureConsistency(env.studies);
  if(!consistency.ok||consistency.untagged!==0||consistency.measures.length!==1||consistency.measures[0]!==contract.measure)throw Error("Bus measure mismatch");
  for(let j=0;j<clean.length;j++)for(const key of ["label","est","se","measure"])if(env.studies[j][key]!==clean[j][key])throw Error("Bus changed "+key);
  return {purpose:"SYNTHETIC TEST ONLY; no clinical release",envelope:env,sidecar:{contract,rows:rows.map(r=>({...r,source_ids:[...r.source_ids]}))}};
}
module.exports={inspectClinicalLedger,validateRows,syntheticEnvelope};
