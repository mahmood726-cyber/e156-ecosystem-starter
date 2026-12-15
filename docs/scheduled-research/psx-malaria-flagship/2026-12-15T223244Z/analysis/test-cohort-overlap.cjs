"use strict";
const assert=require("node:assert/strict");
const {preflight}=require("./cohort-overlap-preflight.cjs");
const c=require("./cohort-overlap-catalog-v0.1.json").rows;
const result=(ids,cat=c)=>preflight(ids,cat);
const cases=[
 ["single EFFORT remains held",()=>{const x=result(["EFF-overall-final"]);return x.selection_structurally_clear&&!x.release_allowed&&!x.bus_export_allowed}],
 ["same record twice",()=>result(["EFF-overall-final","EFF-overall-final"]).issues.some(i=>i.reason.includes("duplicate"))],
 ["whole and country",()=>result(["EFF-overall-final","EFF-ID-final"]).issues.some(i=>i.reason.includes("overlap"))],
 ["two countries",()=>result(["EFF-ID-final","EFF-KH-final"]).issues.some(i=>i.reason.includes("overlap"))],
 ["sensitivity overlap",()=>result(["EFF-overall-final","EFF-PCR-sensitivity"]).issues.some(i=>i.reason.includes("overlap"))],
 ["preprint wrong contrast",()=>result(["EFF-preprint-high-dose-HR"]).issues.some(i=>i.reason.includes("contrast"))],
 ["preprint plus final",()=>result(["EFF-preprint-high-dose-HR","EFF-overall-final"]).issues.some(i=>i.reason.includes("overlap"))],
 ["pooled GATHER with DETECTIVE",()=>result(["GAT-D3-PP-pooled","D3-composite"]).issues.some(i=>i.reason.includes("overlap"))],
 ["pooled safety overlap",()=>result(["D2-D3-GAT-safety-pooled","GAT-composite"]).issues.some(i=>i.reason.includes("overlap"))],
 ["distinct DETECTIVE stages",()=>!result(["D2-composite","D3-composite"]).issues.some(i=>i.reason.includes("overlap"))],
 ["INSPECTOR invalid HR",()=>result(["INS-direct-HR"]).issues.some(i=>i.reason.includes("unsuitable"))],
 ["OR and HR mixed",()=>result(["INS-direct-OR","EFF-overall-final"]).issues.some(i=>i.reason.includes("mixed"))],
 ["wrong CI level",()=>result(["EFF-overall-final"],{...c,"EFF-overall-final":{...c["EFF-overall-final"],ci_level:.95}}).issues.some(i=>i.reason.includes("CI level"))],
 ["unknown record retained for mapping",()=>result(["NEW"]).issues.some(i=>i.reason.includes("unmapped"))],
 ["prototype key not accepted",()=>result(["toString"]).issues.some(i=>i.reason.includes("unmapped"))],
 ["no empty selection",()=>result([]).issues.length===1]
];
for(const [name,fn] of cases)assert.equal(fn(),true,name);
console.log(JSON.stringify({passed:cases.length,cases:cases.map(x=>x[0])}));
