import fs from 'node:fs';
import {reproduce,stage} from './reproduce.mjs';
function runTests(rows,reproduce,stage){
 let tests=[];const ck=(name,p)=>{tests.push({name,pass:!!p});};
 for(const r of rows){let out=reproduce(r);ck(r.id+" valid diagnostic",out.status==="arithmetic-match-only"&&!out.clinicalTransfer);for(let i=0;i<6;i++)ck(r.id+" cell "+i,out.rounded[i]===r.reported[i]);ck(r.id+" wrong level held",reproduce({...r,level:r.level===95?96.6:95}).status==="HOLD");ck(r.id+" changed reported value held",reproduce({...r,reported:r.reported.map((v,i)=>i===0?v+1:v)}).status==="HOLD");}
 const r=rows[0];for(const change of [{x:-1},{x:0},{x:1.5},{n:0},{x:138},{m:Infinity},{week:108},{control:"other"},{family:"other"},{locator:""},{sourceVersion:""},{level:90}])ck("invalid "+JSON.stringify(change),reproduce({...r,...change}).status==="HOLD");
 ck("shared family held",stage(rows).reason.includes("same trial"));ck("duplicate held",stage([r,r]).reason.includes("duplicate"));ck("single result no authorization",stage([r]).clinicalTransfer===false);ck("fake approval flags ignored",reproduce({...r,humanStatus:"verified",clinicalTransfer:true}).clinicalTransfer===false);
 return tests;
}
const rows=JSON.parse(fs.readFileSync(new URL('./contrasts.json',import.meta.url),'utf8'));const tests=runTests(rows,reproduce,stage);console.log(JSON.stringify(tests,null,2));if(tests.some(t=>!t.pass))process.exitCode=1;
