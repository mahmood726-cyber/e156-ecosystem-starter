// Independent JS emulation of pinned native regex, not native PyYAML.
// Usage: node replay-v11.cjs gpt4_continuous_outcomes_test_output.json utils.py
const fs=require('node:fs');
const rows=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const reg=fs.readFileSync(process.argv[3],'utf8').match(/regex = r"([^"]+)"/)[1];
const keys=["intervention","comparator"].flatMap(a=>["mean","standard_deviation","group_size"].map(f=>a+"_"+f));
const num=v=>v==null||v==="x"||v===""||v==="unknown"?null:Number(String(v).replaceAll(",",""));
const g=a=>{if(a.some(v=>v===null||!Number.isFinite(v)))return null;const [m,s,n,c,t,k]=a;return (1-3/(4*(n+k)-9))*(m-c)/Math.sqrt(((n-1)*s*s+(k-1)*t*t)/(n+k-2))};
let diffs=[],nativeErrors=[],strictErrors=[],negative=0,nonSimple=0,refs=0,preds=0;
for(const row of rows){const raw=row.output;if(row.is_chunked)throw Error("Chunked record outside scope");
 if(raw.split("\n").some(l=>/:\s*-\d/.test(l)))negative++;
 const clean=raw.toLowerCase().replaceAll("```","").replaceAll("yaml","").replaceAll("\t","").replaceAll("-x\n","x\n").replaceAll("-\n","x\n").replaceAll("NUMBER","x").replaceAll("NA","x").replaceAll("\n\ncomparator","\ncomparator").replaceAll("*","");
 const y=[...clean.matchAll(new RegExp(reg,"gm"))].map(m=>m[0]).join("");
 let arm="",p={};for(const line of y.split("\n")){const a=line.match(/^\s*(intervention|comparator):\s*$/);if(a){arm=a[1];continue}const b=line.match(/^\s+(mean|standard_deviation|group_size):\s*(.*?)\s*$/);if(b&&arm){const v=b[2].replace(/\s+#.*$/,"");if(!/^(?:x|unknown|[+-]?\d+(?:\.\d*)?(?:e[+-]?\d+)?|\d{1,3}(?:,\d{3})+(?:\.\d+)?)$/i.test(v))nonSimple++;p[arm+"_"+b[1]]=num(v)}}
 const rv=keys.map(k=>num(row[k])),np=keys.map(k=>p[k]??null);
 const a=raw.trim().replace(/^```(?:yaml)?\s*/i,"").replace(/\s*```$/,"").match(/^intervention:\s*\n\s+mean:\s*([^\n]+)\n\s+standard_deviation:\s*([^\n]+)\n\s+group_size:\s*([^\n]+)\n\s*comparator:\s*\n\s+mean:\s*([^\n]+)\n\s+standard_deviation:\s*([^\n]+)\n\s+group_size:\s*([^\n]+)\s*$/i);
 const sp=a?a.slice(1).map(num):Array(6).fill(null), rg=g(rv), ng=g(np), sg=g(sp);
 if(Number.isFinite(rg))refs++;if(Number.isFinite(ng))preds++;
 const s=Number.isFinite(rg)&&Number.isFinite(sg),n=Number.isFinite(rg)&&Number.isFinite(ng);
 if(s)strictErrors.push(sg-rg);if(n)nativeErrors.push(ng-rg);
 if(s!==n)diffs.push({direction:s?"strict_only":"native_only",negativeMeanCount:sp.filter((v,i)=>i%3===0&&v!==null&&v<0).length});
}
const avg=a=>a.reduce((s,v)=>s+v,0)/a.length;const se=a=>Math.sqrt(avg(a.map(v=>(v-avg(a))**2)))/Math.sqrt(a.length);
const stats=a=>({paired:a.length,mae:avg(a.map(Math.abs)),signedSE:se(a),absoluteSE:se(a.map(Math.abs))});
console.log(JSON.stringify({rows:rows.length,refs,preds,negative,nonSimple,native:stats(nativeErrors),strict:stats(strictErrors),diffs},null,2));
