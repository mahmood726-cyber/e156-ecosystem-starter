import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
import {edition,snapshot,draft,compare,adjudicate,makeExport,sha256,canonical,utf8} from "./review-core.mjs";

function runTests(rows){
 const p=snapshot(rows), tests=[];const test=(name,fn)=>{try{if(!fn())throw Error("false");tests.push({name,passed:true})}catch(e){tests.push({name,passed:false,error:String(e)})}};
 const rejects=fn=>{try{fn();return false}catch{return true}};
 const req=(reviewer="Synthetic reviewer A",decision="Agree")=>({reviewer,decision,note:"Synthetic test only — not human approval",at:"2000-01-01T00:00:00.000Z",independentAccess:true,observations:p.dependencies.map(r=>({id:r.id,value:r.value,locator:r.locator,version:r.version}))});
 const a=draft(rows,req()),b=draft(rows,req("Synthetic reviewer B")),u=draft(rows,req("Synthetic reviewer B","Unsure")),c=compare(rows,a,u);
 const ar={adjudicator:"Synthetic adjudicator C",at:"2000-01-02T00:00:00.000Z",resolution:"unresolved",reason:"Synthetic unresolved scenario"};
 const adjud=adjudicate(rows,c,ar);
 test("24 dependencies and exact result",()=>p.dependencies.length===24&&p.arms.experimental.unsuccessful===28&&p.arms.control.unsuccessful===28&&Math.abs(p.rdPP-100*(-56)/(202*200))<1e-12);
 test("order independent digest",()=>snapshot(rows.slice().reverse()).packageDigest===p.packageDigest);
 test("hash abc",()=>sha256("abc")==="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
 test("hash empty",()=>sha256("")==="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855");
 test("UTF8 Unicode length",()=>utf8("é—😀").length===9);
 for(let i=0;i<rows.length;i++){
  const changed=clone(rows);changed[i].locator+=" revised";
  test("source locator change invalidates "+rows[i].id,()=>snapshot(changed).packageDigest!==p.packageDigest&&rejects(()=>compare(changed,a,b)));
 }
 const changed=clone(rows);const inc=k=>changed.find(r=>r.arm==="experimental"&&r.key===k).value++;
 inc("success-n");inc("success-total");inc("cured-followup");
 test("balanced count revision passes arithmetic but invalidates draft",()=>snapshot(changed).packageDigest!==p.packageDigest&&rejects(()=>compare(changed,a,b)));
 test("extra approval field rejected",()=>rejects(()=>snapshot(rows.map((r,i)=>i? r:{...r,humanVerified:true}))));
 test("partial agreement rejected",()=>rejects(()=>draft(rows,{...req(),observations:req().observations.slice(1)})));
 test("duplicate observation rejected",()=>rejects(()=>draft(rows,{...req(),observations:[...req().observations.slice(1),req().observations[1]]})));
 test("false independent access rejected for Agree",()=>rejects(()=>draft(rows,{...req(),independentAccess:false})));
 test("wrong count rejected for Agree",()=>{const q=req();q.observations[0].value++;return rejects(()=>draft(rows,q))});
 test("same normalized reviewer rejected",()=>rejects(()=>compare(rows,a,draft(rows,req("synthetic  reviewer a")))));
 test("injected authorization rejected",()=>rejects(()=>compare(rows,{...a,analysisAuthorized:true},b)));
 test("matching drafts remain held",()=>compare(rows,a,b).status==="matching untrusted drafts; hold"&&!compare(rows,a,b).analysisAuthorized);
 test("uncertainty requires adjudication",()=>c.status==="adjudication required");
 test("same adjudicator rejected",()=>rejects(()=>adjudicate(rows,c,{...ar,adjudicator:a.reviewer})));
 test("adjudicator cannot authorize",()=>rejects(()=>adjudicate(rows,c,{...ar,resolution:"approved"})));
 test("adjudication retains reviews",()=>canonical(adjud.comparison.originalReviews)===canonical([a,u])&&adjud.finalValue===null&&!adjud.analysisAuthorized);
 test("altered comparison rejected",()=>rejects(()=>adjudicate(rows,{...c,status:"approved"},ar)));
 for(const payload of [a,draft(rows,req("Synthetic reviewer D","Disagree")),u,compare(rows,a,b),c,adjud]){
  const x=makeExport(payload);
  test("export roundtrip "+payload.kind+" "+(payload.decision||payload.status||payload.resolution),()=>canonical(JSON.parse(x.text))===canonical(payload)&&x.receipt.byteCount===x.bytes.length&&x.receipt.sha256===sha256(x.text)&&x.receipt.mime.startsWith("application/json")&&JSON.parse(x.text).edition===edition&&!JSON.parse(x.text).analysisAuthorized);
 }
 test("export injected approval rejected",()=>rejects(()=>makeExport({...a,humanVerified:true})));
 return {edition,environment:"Executed V8 JavaScript; no DOM, actual downloads or authenticated humans",passed:tests.filter(t=>t.passed).length,total:tests.length,tests};
}

const rows=JSON.parse(readFileSync(new URL("./dependencies.json",import.meta.url),"utf8")); const result=runTests(rows);const p=snapshot(rows);const native=createHash("sha256").update("é—😀","utf8").digest("hex");if(native!==sha256("é—😀")||result.passed!==result.total)process.exitCode=1;console.log(JSON.stringify({...result,environment:"Node replay",nativeUnicodeHashMatches:native===sha256("é—😀")},null,2));
