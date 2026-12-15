console.log(JSON.stringify((()=>{
// Independent aggregate descriptive check; not a Cox or mixed model reproduction.
const rows=[["WHO stage 3–4 or death",3,3,2,2,1.5,0.25,8.99,0.66],["Serious adverse event",14,14,18,12,1.16,0.54,2.51,0.71],["Grade ≥3 adverse event",31,27,34,26,1.07,0.62,1.83,0.81],["ART-modifying adverse event",5,5,1,1,5.17,0.6,44.25,0.13],["Change in assigned regimen",null,13,null,0,null,null,null,0.0002]];
const cont=[["Total cholesterol 96w",0.6,0.1,0.49],["Total/HDL ratio 96w",0,0,0],["eGFR 96w",10.6,-2.81,13.41],["CD4 48w",-28.9,-17.6,-11.3],["CD4 96w",-55.5,-39.8,-15.7],["CD4/CD8 48w",0.02,-0.04,0.07],["CD4/CD8 96w",0.04,-0.05,0.08],["Weight 48w",3.17,2.34,0.84],["Weight 96w",5.29,4.2,1.09],["BMI 48w",0.74,0.34,0.4],["BMI 96w",1.22,0.63,0.59]];
function wilson(x,n){const z=1.959963984540054,p=x/n,d=1+z*z/n,m=(p+z*z/(2*n))/d,h=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;return [m-h,m+h]}
function compare(a,n,b,m){if(![a,n,b,m].every(Number.isInteger)||n<1||m<1||a<0||b<0||a>n||b>m)throw Error("invalid counts");const p=a/n,q=b/m,[l,u]=wilson(a,n),[v,w]=wilson(b,m),d=p-q;return {LAI_pct:100*p,control_pct:100*q,rd_pp:100*d,lo_pp:100*(d-Math.hypot(p-l,w-q)),hi_pp:100*(d+Math.hypot(u-p,q-v)),rr:q?p/q:null};}
function fisher(a,n,b,m){const total=a+b,N=n+m;const lc=(n,k)=>{let s=0;for(let i=1;i<=k;i++)s+=Math.log((n-i+1)/i);return s};const prob=x=>Math.exp(lc(n,x)+lc(m,total-x)-lc(N,total));let p=0;for(let x=Math.max(0,total-m);x<=Math.min(n,total);x++){const z=prob(x);if(z<=prob(a)*(1+1e-10))p+=z}return p}
const result=rows.map(([label,e,a,f,b,hr,lo,hi,p])=>({label,events_LAI:e,events_control:f,persons_LAI:a,persons_control:b,published_HR:hr,published_HR_CI:hr?[lo,hi]:null,published_p:p,...compare(a,235,b,241)}));
const continuous=cont.map(([label,a,b,d])=>({label,displayed_subtraction:a-b,published_difference:d,absolute_delta:Math.abs(a-b-d),compatible:Math.abs(a-b-d)<=.01500001}));
const rd=13/235,se=Math.sqrt(rd*(1-rd)/235);const regimen={wald_CI_pp:[100*(rd-1.959963984540054*se),100*(rd+1.959963984540054*se)],fisher_two_sided:fisher(13,235,0,241)};
if(result.some(r=>r.lo_pp>r.rd_pp||r.hi_pp<r.rd_pp)||continuous.some(r=>!r.compatible))throw Error("check failed");
if(Math.abs(compare(14,235,12,241).rd_pp-100*(14*241-12*235)/(235*241))>1e-10)throw Error("independent fraction check failed");
if(Math.abs(fisher(13,235,0,241)-fisher(0,241,13,235))>1e-12)throw Error("Fisher symmetry failed");
return {result,continuous,regimen,checks:"interval containment, contrast tolerance, independent rational RD, Fisher symmetry passed"};
})(),null,2));
