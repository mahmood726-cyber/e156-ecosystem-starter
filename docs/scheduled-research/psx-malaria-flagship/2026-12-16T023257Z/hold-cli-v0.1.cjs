"use strict";
// Diagnostic only: stdout is not a clinical bus envelope or release approval.
const fs=require("node:fs");
const crypto=require("node:crypto");
const {TextDecoder}=require("node:util");
const PIN="5ed77a99864a13d52a6ea0609b9edc3dc026e40b";
function gitBlob(bytes){
  if(!Buffer.isBuffer(bytes))throw Error("Expected raw Buffer");
  return crypto.createHash("sha1").update(`blob ${bytes.length}\0`).update(bytes).digest("hex");
}
function readPinned(bytes,pin){
  if(!/^[a-f0-9]{40}$/.test(pin)||gitBlob(bytes)!==pin)throw Error("Ledger byte pin mismatch; re-audit required");
  return JSON.parse(new TextDecoder("utf-8",{fatal:true,ignoreBOM:true}).decode(bytes));
}
function run(args,{read=fs.readFileSync,write=s=>process.stdout.write(s),err=s=>process.stderr.write(s),diagnose}={}){
  try{
    if(args.length<2||args.some(s=>typeof s!=="string"||!s||s.startsWith("-")))throw Error("Usage: node hold-cli-v0.1.cjs LEDGER.json CATALOG_ID [CATALOG_ID ...]");
    const [path,...selection]=args;
    const ledger=readPinned(read(path),PIN);
    const result=(diagnose??require("./integrated-hold-v0.1.cjs").diagnose)(selection,ledger,PIN);
    if(result.release_allowed!==false||result.bus_export_allowed!==false||Object.hasOwn(result,"envelope"))throw Error("Unsafe diagnostic output");
    write(JSON.stringify(result,null,2)+"\n");
    return result.structural_diagnostics_clear===true?0:3;
  }catch(e){err("HOLD: "+e.message+"\n");return 2;}
}
if(require.main===module)process.exitCode=run(process.argv.slice(2));
module.exports={gitBlob,readPinned,run};
