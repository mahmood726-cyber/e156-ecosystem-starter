"use strict";
function fixtureTests(ledger,blob,bus,api){
 const {inspectClinicalLedger,validateRows,syntheticEnvelope}=api;
 let checks=0;const assert=(x,m)=>{if(!x)throw Error(m);checks++};const rejects=(fn,m)=>{let ok=false;try{fn()}catch(e){ok=true}assert(ok,m)};
 const c={project:"PSX-MAL-01",outcome:"fixture recurrence",estimand:"fixture assignment",population:"fixture ITT",time_window:"fixture 180 days",direction:"TQ/PQ",measure:"RR",method:"fixture log RR"};
 const r=(n)=>({...c,cohort:"FIXTURE-"+n,label:"FIXTURE-"+n,est:n/10,se:.2,ci_level:.95,source_ids:["SYNTHETIC-"+n],overlap:false});
 const rows=[r(1),r(2)];
 const a=inspectClinicalLedger(ledger,blob);
 assert(a.release_allowed===false&&a.bus_export_allowed===false,"hold");
 assert(a.counts.items===91,"ledger count");assert(a.counts.hold===91,"all held");assert(a.counts.missing_hash===91,"all missing hash");
 assert(Object.keys(a.by_trial).length===5,"trial count");
 const fake=JSON.parse(JSON.stringify(ledger));for(const i of fake.items){i.analysis_status="APPROVED";i.source_document_sha256="a".repeat(64)}fake.approved=true;
 assert(!inspectClinicalLedger(fake,blob).release_allowed,"forged approval cannot open gate");
 rejects(()=>inspectClinicalLedger(ledger,"bad"),"bad blob");
 rejects(()=>inspectClinicalLedger({...ledger,items:[...ledger.items,ledger.items[0]]},blob),"duplicate item");
 rejects(()=>inspectClinicalLedger({...ledger,items:[{...ledger.items[0],trial:"NEW"}]},blob),"unmapped cohort explicitly blocked");
 const e=syntheticEnvelope(rows,c,bus);assert(e.envelope.studies.length===2,"bus retained");assert(e.sidecar.rows[0].source_ids[0]==="SYNTHETIC-1","sidecar retained");
 assert(e.envelope.studies.every(x=>x.measure==="RR"),"measure retained");
 for(const [k,v] of [["measure","HR"],["outcome","different"],["estimand","different"],["population","different"],["time_window","different"],["direction","PQ/TQ"],["method","different"],["project","other"],["cohort","FIXTURE-1"],["label","FIXTURE-1"],["est",NaN],["est",Infinity],["se",0],["se",-1],["se",1e200],["se",1e-200],["ci_level",1],["ci_level",undefined],["overlap",true],["overlap",undefined],["source_ids",[]],["source_ids",["SYNTHETIC-1"]],["source_ids",["SYNTHETIC-2","SYNTHETIC-2"]]])rejects(()=>validateRows([r(1),{...r(2),[k]:v}],c),k+" rejected");
 rejects(()=>validateRows([],c),"empty");
 rejects(()=>validateRows(rows,{...c,measure:""}),"missing measure");
 rejects(()=>syntheticEnvelope([{...r(1),cohort:"EFF",label:"EFF"}],c,bus),"clinical data not permitted");
 rejects(()=>syntheticEnvelope(rows,c,{...bus,buildEnvelope:x=>({...bus.buildEnvelope(x),studies:[]})}),"bus row loss");
 rejects(()=>syntheticEnvelope(rows,c,{...bus,buildEnvelope:x=>{let e=bus.buildEnvelope(x);e.studies[0].est=99;return e}}),"bus mutation");
 return {assertions:checks,hold_audit:a};
}
const fs=require("node:fs");const path=require("node:path");const crypto=require("node:crypto");const api=require("./transfer-hold.cjs");const bus=require("./vendor/allmeta/ma-studies-v1.cjs");const bytes=fs.readFileSync(path.join(__dirname,"../extraction/primary-source-ledger-v0.3.json"));const blob=crypto.createHash("sha1").update("blob "+bytes.length+"\0").update(bytes).digest("hex");if(blob!=="5ed77a99864a13d52a6ea0609b9edc3dc026e40b")throw Error("Unexpected ledger blob");console.log(JSON.stringify(fixtureTests(JSON.parse(bytes),blob,bus,api),null,2));
