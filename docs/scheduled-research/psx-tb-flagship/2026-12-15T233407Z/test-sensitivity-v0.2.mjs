import {source,bounds,scenarios,scenario,scenarioExport,reviewExport,csvExport} from "./sensitivity-v0.2.mjs";
console.log(JSON.stringify((()=>{const tests=[];function ok(name,condition){tests.push({name,pass:!!condition});if(!condition)throw Error(name)}function reject(fn){try{fn();return false}catch{return true}}
for(const [mode,a,b] of [["eligible",1,6],["randomized",14,15]]){
 const grid=scenarios(16,137,56,137,a,b);
 ok(mode+" rows",grid.rows.length===(a+1)*(b+1));
 ok(mode+" min",Math.abs(grid.r.min-grid.rows.reduce((m,x)=>Math.min(m,x.rd),Infinity))<1e-12);
 ok(mode+" max",Math.abs(grid.r.max-grid.rows.reduce((m,x)=>Math.max(m,x.rd),-Infinity))<1e-12);
 for(const row of grid.rows){const p=scenarioExport(String(row.experimentalAssumedEvents),String(row.controlAssumedEvents),mode);if(Math.abs(p.result.rd-row.rd)>1e-12||p.humanVerified||p.release)throw Error("scenario round trip")}
 ok(mode+" all scenario JSON payloads match grid",true);
 ok(mode+" CSV field order and numeric values",csvExport("0","0",mode).trim().split("\n")[1]===["TB-PRACTECAL","72-week unfavorable composite",mode,"hypothetical",0,137+a,0,137+b,16/(137+a)-56/(137+b),false,false].join(","));
}
for(const s of [""," ","-1","1.0","1e0","0x1","NaN","Infinity","01","2","9007199254740992"]){ok("invalid input "+JSON.stringify(s),scenario(s,"0").state==="invalid");ok("invalid export "+JSON.stringify(s),reject(()=>scenarioExport(s,"0","eligible")))}
ok("bad mode",reject(()=>csvExport("0","0","bogus")));
ok("zero dimension grid cap",reject(()=>scenarios(1,10,1,10,20000,0)));
ok("product grid cap",reject(()=>scenarios(1,10,1,10,100,100)));
ok("exact grid cap",scenarios(1,10,1,10,99,99).rows.length===10000);
ok("analytic large bounds independent of grid",Number.isFinite(bounds(1,10,1,10,20000,0).min));
ok("invalid numerator",reject(()=>bounds(11,10,1,10,0,0)));
ok("source immutable",Object.isFrozen(source));
ok("source not altered by edit",scenarioExport("1","6","eligible").source.experimentalEvents===16);
ok("review not scenario",!Object.hasOwn(reviewExport("Synthetic reviewer","Agree","Synthetic observation"),"result"));
ok("review not verification",reviewExport("Synthetic reviewer","Agree","Synthetic observation").humanVerified===false);
ok("reject empty reviewer",reject(()=>reviewExport(" ","Agree","x")));
ok("reject unknown decision",reject(()=>reviewExport("Synthetic","Approve","x")));
ok("reject empty observation",reject(()=>reviewExport("Synthetic","Unsure"," ")));
return {tests,passed:tests.length,scope:"V8 actual function execution; synthetic reviewer only; no browser or human decisions",scenarioPayloadsChecked:254};})(),null,2));
