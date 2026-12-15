// PSX-TB-01. Research hold. Conditional bounds, not actual treatment effects.
export const version="2026-12-15T233407Z";
export const source=Object.freeze({trial:"TB-PRACTECAL",doi:"10.1016/S2213-2600(23)00389-2",locator:"PDF pp6–7, Tables 1–2; final report",outcome:"72-week unfavorable composite",experimentalArm:"BPaLM",controlArm:"standard care",experimentalEvents:16,experimentalAssessable:137,controlEvents:56,controlAssessable:137,experimentalEligible:138,controlEligibleIncludingSwitches:143,experimentalRandomized:151,controlRandomized:152,status:"AI transcription; independent human review pending"});
export function bounds(e,n,c,m,a,b){
 if(![e,n,c,m,a,b].every(Number.isSafeInteger)||n<=0||m<=0||e<0||c<0||e>n||c>m||a<0||b<0||n+a>100000||m+b>100000)throw Error("invalid counts");
 return {min:e/(n+a)-(c+b)/(m+b),max:(e+a)/(n+a)-c/(m+b),observed:e/n-c/m};
}
export function scenarios(e,n,c,m,a,b){
 const r=bounds(e,n,c,m,a,b);
 if((a+1)*(b+1)>10000)throw Error("scenario grid exceeds 10000 rows; use analytic bounds");
 const rows=[];for(let x=0;x<=a;x++)for(let y=0;y<=b;y++)rows.push({experimentalAssumedEvents:x,controlAssumedEvents:y,rd:(e+x)/(n+a)-(c+y)/(m+b)});
 return {r,rows};
}
function strict(s,max){if(typeof s!=="string"||!/^(0|[1-9][0-9]*)$/.test(s))return null;const n=Number(s);return Number.isSafeInteger(n)&&n<=max?n:null}
export function scenario(x,y,mode="eligible"){
 if(mode!=="eligible"&&mode!=="randomized")return {state:"invalid",rd:null};
 const a=mode==="eligible"?1:14,b=mode==="eligible"?6:15;
 const i=strict(x,a),j=strict(y,b);
 if(i===null||j===null)return {state:"invalid",rd:null};
 return {state:"hypothetical",mode,experimentalAssumedEvents:i,controlAssumedEvents:j,experimentalDenominator:137+a,controlDenominator:137+b,rd:(16+i)/(137+a)-(56+j)/(137+b),uncertainty:"deterministic scenario; not a CI",release:false};
}
export function scenarioExport(x,y,mode){
 const result=scenario(x,y,mode);if(result.state==="invalid")throw Error("invalid scenario; export blocked");
 return {schema:"psx-tb-scenario-v0.2",version,source:{...source},result,humanVerified:false,release:false};
}
export function reviewExport(name,decision,observations){
 if(typeof name!=="string"||typeof observations!=="string"||!name.trim()||!observations.trim()||!["Agree","Disagree","Unsure"].includes(decision))throw Error("invalid review draft");
 return {schema:"psx-tb-source-review-draft-v0.2",version,source:{...source},reviewer:name.trim(),decision,observations:observations.trim(),status:"self-declared draft, not independent verification or approval",humanVerified:false,release:false};
}
export function csvExport(x,y,mode){
 const p=scenarioExport(x,y,mode),r=p.result;
 return "trial,outcome,mode,state,experimental_assumed_events,experimental_denominator,control_assumed_events,control_denominator,rd,human_verified,release\n"+["TB-PRACTECAL","72-week unfavorable composite",r.mode,r.state,r.experimentalAssumedEvents,r.experimentalDenominator,r.controlAssumedEvents,r.controlDenominator,r.rd,false,false].join(",")+"\n";
}
