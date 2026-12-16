import {parseToken,routeRows} from "./gate.mjs";
export function run(){const checks=[];function ok(name,b){checks.push({name,pass:!!b})}
const cases=[
["−29.2","plain","decimal",-29.2],["-29.2","plain","decimal",-29.2],["-1,234.5","en-US","decimal",-1234.5],["−1.234,5","de-DE","decimal",-1234.5],["1,234","en-US","count",1234],["1.234","de-DE","count",1234],["1,234","de-DE","decimal",1.234],["1e-3","plain","decimal",.001],["−1E+2","plain","decimal",-100],["0","plain","count",0],["1,234",null,"count",null],["1,23","en-US","decimal",null],["1.23","de-DE","decimal",null],["1,234","plain","decimal",null],["1.2.3","plain","decimal",null],["1e309","plain","decimal",null],["1e-999","plain","decimal",null],["NaN","plain","decimal",null],["Infinity","plain","decimal",null],["-1","plain","count",null],["1.0","plain","count",null],["1e2","plain","count",null],["9007199254740992","plain","count",null],["9007199254740991","plain","count",9007199254740991],["0.0000000000000000001","plain","count",null],["1.00000000000000001","plain","count",null],[" 1","plain","count",null],["1%","plain","decimal",null],["1−2","plain","decimal",null],["0x10","plain","count",null]];
for(const [raw,format,kind,want] of cases){const p=parseToken(raw,format,kind);ok(JSON.stringify([raw,format,kind]),p.value===want&&p.raw===raw&&p.format===format&&p.status===(want===null?"hold":"parsed"))}
const token=raw=>({raw,format:"plain"});const fixture={key:"synthetic-A",e:token("2"),n:token("10"),c:token("3"),m:token("10"),stratum:"A",estimand:"assignment",sourceStatus:"verified",conflict:false,exchangeability:true,release:true,humanVerified:true};
const rows=routeRows([fixture,{...fixture,key:"bad-n",n:token("0")},{...fixture,key:"bad-e",e:token("11")},{...fixture,key:"missing-e",e:null},{...fixture,key:"adaptive",stratum:"B"},{...fixture,key:"pp",estimand:"per-protocol"},{...fixture,key:"conflict",conflict:true},{...fixture,key:"pending",sourceStatus:"AI-only"},{...fixture,key:"duplicate"},{...fixture,key:"duplicate"},null,{...fixture,key:"unresolved",exchangeability:false}]);
ok("preserve every row",rows.length===12);
ok("valid arithmetic survives invalid neighbors",rows[0].arithmeticEligible);
ok("invalid cells held",rows.slice(1,4).every(r=>!r.arithmeticEligible));
ok("adaptive separate",rows[4].reasons.includes("not primary stratum A"));
ok("PP separate",rows[5].reasons.includes("estimand unresolved or different"));
ok("conflict retained",rows[6].reasons.includes("source conflict unresolved"));
ok("AI status held",rows[7].reasons.includes("source verification pending"));
ok("both duplicate keys held",rows.slice(8,10).every(r=>!r.arithmeticEligible));
ok("malformed row retained",!rows[10].arithmeticEligible);
ok("exchangeability held",rows[11].reasons.includes("exchangeability unresolved"));
ok("forged flags never authorize",rows.every(r=>r.release===false&&r.clinicalEligible===false));
ok("no effect values emitted",rows.every(r=>!("effect" in r)));
ok("original raw retained",rows[0].source.e.raw==="2");
return {checks,passed:checks.filter(x=>x.pass).length,failed:checks.filter(x=>!x.pass).length,scope:"synthetic fixtures only; actual V8 execution; no clinical approval"};
}
console.log(JSON.stringify(run(),null,2));
