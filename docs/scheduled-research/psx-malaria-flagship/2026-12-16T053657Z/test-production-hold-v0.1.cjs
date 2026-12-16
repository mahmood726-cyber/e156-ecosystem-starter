"use strict";
// Run only in authorized private checkout. No output files or clinical transfer.
const {test}=require("node:test");
const assert=require("node:assert/strict");
const {spawnSync}=require("node:child_process");
const fs=require("node:fs");
const path=require("node:path");
const os=require("node:os");
const ledger=path.join(__dirname,"../extraction/primary-source-ledger-v0.3.json");
const cli=path.join(__dirname,"hold-cli-v0.1.cjs");
function call(ids,file=ledger){return spawnSync(process.execPath,[cli,file,...ids],{encoding:"utf8"});}
test("original production ledger: structural clear, still HOLD",()=>{
 const p=call(["EFF-overall-final"]);assert.equal(p.status,0,p.stderr);
 const r=JSON.parse(p.stdout);assert.equal(r.structural_diagnostics_clear,true);
 assert.deepEqual(r.hold_counts,{items:91,missing_hash:91,hold:91});
 assert.equal(r.release_allowed,false);assert.equal(r.bus_export_allowed,false);
 assert.equal(Object.hasOwn(r,"envelope"),false);
});
test("nested cohort rejected",()=>{const p=call(["EFF-overall-final","EFF-ID-final"]);assert.equal(p.status,3,p.stderr);assert.ok(JSON.parse(p.stdout).issues.some(i=>i.reason.includes("overlap")));});
test("mixed estimand rejected",()=>{const p=call(["EFF-overall-final","INS-direct-OR"]);assert.equal(p.status,3,p.stderr);assert.ok(JSON.parse(p.stdout).issues.some(i=>i.reason.includes("mixed estimand")));});
test("changed bytes fail before diagnostics",()=>{const dir=fs.mkdtempSync(path.join(os.tmpdir(),"psx-hold-"));try{const pth=path.join(dir,"ledger.json");fs.writeFileSync(pth,Buffer.concat([fs.readFileSync(ledger),Buffer.from("\n")]));const p=call(["EFF-overall-final"],pth);assert.equal(p.status,2);assert.equal(p.stdout,"");assert.match(p.stderr,/pin mismatch/);}finally{fs.rmSync(dir,{recursive:true,force:true});}});
