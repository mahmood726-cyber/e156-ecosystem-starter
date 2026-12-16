import {prepare,stage,draft,compare,adjudicate,edition} from "./bound.mjs";
import {sha256,digest} from "./hash.mjs";
export function run(){
 const row={trialFamily:"SYN-A",contrast:"short-long",outcome:"unfavorable-sustained",definition:"synthetic composite",population:"synthetic eligible",estimand:"assignment",anchor:"randomization",stratum:"A",strategy:"fixed",comparator:"synthetic long",measure:"RR",adjustment:"unadjusted",unit:"participants",week:76,sourceId:"SYN report",sourceVersion:"v1",sourceUrl:"https://example.invalid/source",sourceScope:"publisher-table",locator:"synthetic Table 1",cells:[3,1000,5,1000],tokens:["3","1,000","5","1,000"].map((raw,i)=>({raw,format:"en-US",role:["experimentalEvents","experimentalTotal","controlEvents","controlTotal"][i],locator:"synthetic cell "+i}))};
 const p=prepare(row),req={reviewer:"Synthetic A",decision:"Agree",at:"2000-01-01T00:00:00.000Z",note:"Synthetic only",observations:row.tokens,independentAccess:true},a=draft(row,req),b=draft(row,{...req,reviewer:"Synthetic B"}),u=draft(row,{...req,reviewer:"Synthetic B",decision:"Unsure",observations:[],independentAccess:false}),c=compare(row,a,u),ar={adjudicator:"Synthetic C",at:"2000-01-02T00:00:00.000Z",resolution:"unresolved",reason:"Synthetic discrepancy only"};
 const checks=[],ck=(name,f)=>{try{checks.push({name,pass:f()===true})}catch(e){checks.push({name,pass:false,error:String(e)})}},reject=f=>{try{f();return false}catch{return true}},clone=x=>JSON.parse(JSON.stringify(x));
 ck("SHA256 abc known answer",()=>sha256("abc")==="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
 ck("SHA256 empty known answer",()=>sha256("")==="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855");
 ck("valid raw grouping",()=>p.cells[1]===1000&&p.parsed[1].raw==="1,000");
 ck("source role recorded",()=>p.parsed[0].role==="experimentalEvents");
 ck("hold even valid",()=>!stage([row]).analysisAuthorized&&stage([row]).busEnvelope===null);
 ck("matching is nonauthorizing",()=>compare(row,a,b).status==="matching untrusted drafts; hold"&&!compare(row,a,b).analysisAuthorized);
 ck("uncertainty routes adjudication",()=>c.status==="adjudication required");
 ck("adjudication held",()=>adjudicate(row,c,ar).finalValue===null&&!adjudicate(row,c,ar).analysisAuthorized);
 for(const [key,value] of Object.entries({sourceVersion:"v2",sourceScope:"abstract-only",sourceUrl:"https://example.invalid/changed",locator:"Table 2",definition:"changed definition",week:72,population:"changed population",estimand:"adherence",comparator:"changed control",measure:"OR"})){
  ck("stale "+key,()=>reject(()=>compare({...row,[key]:value},a,b)));
 }
 ck("raw same value change invalidates",()=>{const x=clone(row);x.tokens[1].raw="1000";return prepare(x).packageDigest!==p.packageDigest&&reject(()=>compare(x,a,b))});
 ck("format same value change invalidates",()=>{const x=clone(row);x.tokens[0].format="plain";return reject(()=>compare(x,a,b))});
 ck("cell locator change invalidates",()=>{const x=clone(row);x.tokens[1].locator="new";return reject(()=>compare(x,a,b))});
 ck("wrong role rejected",()=>{const x=clone(row);x.tokens[0].role=x.tokens[1].role;return reject(()=>prepare(x))});
 ck("wrong locale rejected",()=>{const x=clone(row);x.tokens[1].format="de-DE";return reject(()=>prepare(x))});
 ck("derived count mutation rejected",()=>reject(()=>prepare({...row,cells:[4,1000,5,1000]})));
 ck("duplicate result hold",()=>stage([row,row]).preflight.rows.every(r=>!r.structuralCandidate));
 ck("adaptive stratum held",()=>!stage([{...row,stratum:"B"}]).preflight.rows[0].structuralCandidate);
 ck("missing independent access rejected",()=>reject(()=>draft(row,{...req,independentAccess:false})));
 ck("same name normalization",()=>reject(()=>compare(row,a,draft(row,{...req,reviewer:"synthetic  a"}))));
 ck("invalid observed value",()=>{const x=clone(req);x.observations[0].raw="4";return reject(()=>draft(row,x))});
 ck("wrong observed locator",()=>{const x=clone(req);x.observations[0].locator="wrong";return reject(()=>draft(row,x))});
 ck("tampered draft authorization",()=>reject(()=>compare(row,{...a,analysisAuthorized:true},b)));
 ck("tampered draft package digest",()=>reject(()=>compare(row,{...a,packageDigest:"0".repeat(64)},b)));
 ck("tampered observation value",()=>{const x=clone(a);x.observations[0].value=9;return reject(()=>compare(row,x,b))});
 ck("adjudicator same reviewer",()=>reject(()=>adjudicate(row,c,{...ar,adjudicator:"synthetic a"})));
 ck("adjudicator cannot approve",()=>reject(()=>adjudicate(row,c,{...ar,resolution:"approve"})));
 ck("adjudication prior timestamp rejected",()=>reject(()=>adjudicate(row,c,{...ar,at:req.at})));
 ck("comparison tampered",()=>reject(()=>adjudicate(row,{...c,status:"matching"},ar)));
 ck("matching review no adjudication",()=>reject(()=>adjudicate(row,compare(row,a,b),ar)));
 ck("review JSON readback",()=>compare(row,clone(a),clone(b)).status==="matching untrusted drafts; hold");
 ck("adjudication JSON readback",()=>digest(adjudicate(row,clone(c),ar))===digest(adjudicate(row,c,ar)));
 ck("edition on all outputs",()=>[p,a,c,adjudicate(row,c,ar),stage([row])].every(x=>x.edition===edition));
 ck("injected release flag ignored",()=>!prepare({...row,analysisAuthorized:true}).analysisAuthorized);
 return {edition,syntheticOnly:true,checks,passed:checks.filter(c=>c.pass).length,total:checks.length,fixturePackage:p};
}
