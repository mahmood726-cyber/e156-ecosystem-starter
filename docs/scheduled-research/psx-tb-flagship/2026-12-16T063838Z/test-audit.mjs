function runTests(rows,audit){
 const results=[];function check(name,fn){try{if(!fn())throw Error("false");results.push({name,pass:true})}catch(e){results.push({name,pass:false,error:String(e)})}}
 const x=audit(rows[0]),y=audit(rows[1]);
 check("failure crude RD cross product",()=>Math.abs(x.crudeRD-x.independentRD)<1e-10);
 check("resistance crude RD cross product",()=>Math.abs(y.crudeRD-y.independentRD)<1e-10);
 check("failure RD outside interval flagged",()=>x.issues.includes("RD_POINT_OUTSIDE_REPORTED_INTERVAL"));
 check("resistance RD inside interval",()=>!y.issues.includes("RD_POINT_OUTSIDE_REPORTED_INTERVAL"));
 check("failure RR direction consistent",()=>!x.issues.includes("RR_DIRECTION_DISAGREES_WITH_CRUDE_COUNTS"));
 check("resistance RR direction flagged",()=>y.issues.includes("RR_DIRECTION_DISAGREES_WITH_CRUDE_COUNTS"));
 check("resistance crude RR zero",()=>y.crudeRR===0);
 check("half-cell RR remains below one",()=>y.illustrativeHalfCellRR<1);
 check("reported RD rounded agrees with crude",()=>Math.round(x.crudeRD)===rows[0].rdPer1000&&Math.round(y.crudeRD)===rows[1].rdPer1000);
 check("interval with point included not flagged",()=>!audit({...rows[0],rdUpper:211}).issues.includes("RD_POINT_OUTSIDE_REPORTED_INTERVAL"));
 check("rounding tolerance",()=>!audit({...rows[0],rdLower:-70,rdUpper:-69.4}).issues.includes("RD_POINT_OUTSIDE_REPORTED_INTERVAL"));
 check("zero comparator events undefined",()=>audit({...rows[1],controlEvents:0}).crudeRR===null);
 for(const [field,value] of [["experimentalEvents",-1],["experimentalEvents",71],["controlEvents",1.2],["controlN",0],["rr",Infinity],["rrLower",2],["rdUpper",-500]])check("reject "+field+"="+value,()=>{try{audit({...rows[0],[field]:value});return false}catch{return true}});
 check("source unchanged",()=>rows[0].rdUpper===-211&&rows[1].rr===1.70);
 check("always locked",()=>[x,y,audit({...rows[0],humanVerified:true,analysisAuthorized:true})].every(z=>!z.humanVerified&&!z.analysisAuthorized&&z.busEnvelope===null));
 return results;
}
import {audit} from './audit.mjs';
import fs from 'node:fs';
const rows=JSON.parse(fs.readFileSync(new URL('./source-facts.json',import.meta.url),'utf8'));
const checks=runTests(rows,audit);console.log(JSON.stringify(checks,null,2));if(checks.some(x=>!x.pass))process.exitCode=1;
