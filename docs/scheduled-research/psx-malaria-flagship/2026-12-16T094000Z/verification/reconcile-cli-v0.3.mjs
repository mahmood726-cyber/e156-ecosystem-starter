import {readFileSync,writeFileSync} from "node:fs";
import {createHash} from "node:crypto";
import {reconcile} from "./reconcile.mjs";
// Usage: node reconcile-cli-v0.3.mjs LEDGER OUTPUT [--adjudication FILE] [REVIEW ...]
// Output must be a NEW file; never overwrite a prior report. Keep named data private.
const [ledgerPath,out,...args]=process.argv.slice(2);
if(!ledgerPath||!out)throw Error("Usage: ledger output [--adjudication file] [review ...]");
let adjudication=null;const exports=[];
for(let i=0;i<args.length;i++){if(args[i]==="--adjudication"){if(adjudication||!args[i+1])throw Error("Invalid adjudication argument");adjudication=JSON.parse(readFileSync(args[++i],"utf8"))}else exports.push(JSON.parse(readFileSync(args[i],"utf8")))}
const bytes=readFileSync(ledgerPath);
const pin=createHash("sha1").update(Buffer.from("blob "+bytes.length+"\0")).update(bytes).digest("hex");
const accepted=new Set(["c245d4649cc51b54e9708c358ad48ce5fdf1c371","5ed77a99864a13d52a6ea0609b9edc3dc026e40b","d83d78983264ee920c37bb0367541dd0457beacc","1e81aae66c1840b562941dd6803774f45f7df8aa"]);
if(!accepted.has(pin))throw Error("Unexpected ledger bytes; create a new versioned integration rather than migrating approvals");
const result=reconcile(JSON.parse(new TextDecoder("utf-8",{fatal:true}).decode(bytes)),pin,exports,adjudication);
writeFileSync(out,JSON.stringify(result,null,2)+"\n",{flag:"wx",mode:0o600});
console.log(JSON.stringify({ledger_blob:pin,counts:result.counts,release_allowed:false}));
