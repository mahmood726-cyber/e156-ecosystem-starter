/* PSX-MAL-01: synthetic model audit only; no clinical pooling.
   Run: node psx-malaria/analysis/fixture-audit.cjs
   Reference formulas here are independent of the vendored implementation. */
const core = require("./vendor/allmeta/ma-core.cjs");
const bus = require("./vendor/allmeta/ma-studies-v1.cjs");
const ledger = require("../extraction/primary-source-ledger-v0.3.json");
let passed=0;
function check(name, yes) { if(!yes) throw Error(name); passed++; }
function near(name,a,b,tol=1e-7){check(name,Number.isFinite(a)&&Math.abs(a-b)<=tol);}
const tcrit={2:4.302652729696142,3:3.182446305284263,4:2.7764451051977987};
const zcrit=1.959963984540054;
function reference(y,v,tau,floor=true,knha=true) {
  const k=y.length,w=v.map(x=>1/(x+tau)),sw=w.reduce((a,b)=>a+b,0);
  const mu=y.reduce((a,b,i)=>a+b*w[i],0)/sw;
  const q=y.reduce((a,b,i)=>a+w[i]*(b-mu)**2,0)/(k-1);
  const se=Math.sqrt((knha?(floor?Math.max(1,q):q):1)/sw);
  const z=knha?tcrit[k-1]:zcrit;
  const w0=v.map(x=>1/x), s=w0.reduce((a,b)=>a+b,0);
  const m0=y.reduce((a,b,i)=>a+b*w0[i],0)/s;
  const Q=y.reduce((a,b,i)=>a+w0[i]*(b-m0)**2,0);
  const s2=(k-1)*s/(s*s-w0.reduce((a,b)=>a+b*b,0));
  return {tau2:tau,mu,se,ciLo:mu-z*se,ciHi:mu+z*se,Q,I2:100*tau/(tau+s2),q};
}
function equalTau(y,v){const m=y.reduce((a,b)=>a+b,0)/y.length;return Math.max(0,y.reduce((a,b)=>a+(b-m)**2,0)/(y.length-1)-v);}
const fits=[];
for(const y of [[-.4,.2,.8],[.2,.21,.19],[0,0,0],[.1,.2,.5,.8],[.1,.2,.3,.4,.5]]){
 const v=y.map(()=>.04), tau=equalTau(y,.04);
 for(const [knha,floor] of [[true,true],[true,false],[false,false]]){
   const a=core.pool(y,v,{method:"REML",knha,knhaFloor:floor,level:.95});
   const b=reference(y,v,tau,floor,knha);
   for(const key of ["tau2","mu","se","ciLo","ciHi","Q","I2"]) near("equal-var "+y+" "+knha+"/"+floor+" "+key,a[key],b[key],2e-7);
   fits.push({y,knha,floor,tau2:a.tau2,se:a.se});
 }
 const fe=core.pool(y,v,{method:"FE",knha:false,level:.95});
 const f=reference(y,v,0,false,false);
 for(const key of ["tau2","mu","se","ciLo","ciHi","Q"]) near("FE "+key,fe[key],f[key]);
}
const y=[0,0,3.825181659653519],v=[.0001,.0001,1];
// Upstream docs/reml-global-validation.md reference: narrow competing mode.
const narrow=core.pool(y,v,{method:"REML",knha:true,knhaFloor:true});
near("upstream published difficult reference tau2",narrow.tau2,3.81916533271494,1e-6);
const nr=reference(y,v,3.81916533271494,true,true);
for(const key of ["mu","se","ciLo","ciHi","Q","I2"]) near("narrow "+key,narrow[key],nr[key],1e-6);
const p=core.pool([-.4,.2,.8],[.04,.04,.04],{method:"REML",knha:true,knhaFloor:true,pi:true});
near("prediction interval lower",p.piLo,p.mu-tcrit[2]*Math.sqrt(p.tau2+p.se*p.se));
near("prediction interval upper",p.piHi,p.mu+tcrit[2]*Math.sqrt(p.tau2+p.se*p.se));
// EFFORT reported interval 97.55%, not a 95% CI. Calculation is a QA
// demonstration from published rounded numbers, not a release-ready effect.
const lo=.39,hi=1.05,point=.64,level=.9755;
const z=core._qnorm((1+level)/2);
const se=(Math.log(hi)-Math.log(lo))/(2*z);
const default95=bus.fromCI(point,lo,hi,"ratio").se;
check("95% helper differs materially",default95/se>1.1);
check("mixed ratio tags blocked by helper",!bus.measureConsistency([{measure:"HR"},{measure:"RR"}]).ok);
check("untagged legacy rows allowed by helper",bus.measureConsistency([{measure:"HR"},{}]).ok);
check("untagged row explicitly identified",bus.measureConsistency([{measure:"HR"},{}]).untagged===1);
check("all ledger items held",ledger.items.length===91&&ledger.items.every(x=>x.analysis_status==="HOLD"));
check("no source document hash",ledger.items.every(x=>x.source_document_sha256===null));
console.log(JSON.stringify({scope:"synthetic fixtures and source interval QA only; no clinical pooling",passed,effort:{level,z,se,default95,relativeInflation:default95/se-1},fits,narrowTau:narrow.tau2,held:ledger.items.length},null,2));
