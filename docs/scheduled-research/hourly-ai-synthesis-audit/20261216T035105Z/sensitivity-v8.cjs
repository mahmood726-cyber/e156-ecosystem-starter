// Independent scoped replay; node sensitivity-v8.cjs <pinned source checkout>
// No article retrieval, model inference or native YAML replay. HOLD; human review pending.
const fs=require('node:fs'),path=require('node:path');
const models=['gpt4','gpt35','mistral7B','olmo7B'];
const keys=['intervention_events','intervention_group_size','comparator_events','comparator_group_size'];
const num=v=>typeof v==='number'?v:typeof v==='string'&&/^[+-]?\d+$/.test(v.replace(/,/g,'').trim())?Number(v.replace(/,/g,'')):null;
const valid=a=>a.every(Number.isInteger)&&a[0]>=0&&a[2]>=0&&a[1]>0&&a[3]>0&&a[0]<=a[1]&&a[2]<=a[3];
const parse=r=>{if(r.is_chunked||typeof r.output!=='string')return null;const s=r.output.trim().replace(/^\x60\x60\x60(?:yaml)?\s*\n/i,'').replace(/\n?\x60\x60\x60\s*$/,'').trim();const m=s.match(/^intervention:\s*\n\s*events:\s*(\d+|x)\s*\n\s*group_size:\s*(\d+|x)\s*\n\s*comparator:\s*\n\s*events:\s*(\d+|x)\s*\n\s*group_size:\s*(\d+|x)\s*$/i);return m?m.slice(1).map(num):null;};
const lor=a=>Math.log((a[0]+.5)/(a[1]-a[0]+.5))-Math.log((a[2]+.5)/(a[3]-a[2]+.5));
const inputs={};for(const m of models)inputs[m]=JSON.parse(fs.readFileSync(path.join(process.argv[2],'evaluation/outputs/binary_outcomes',m+'_binary_outcomes_test_output.json'),'utf8'));
const base=new Map(inputs.gpt4.map(r=>[r.id,r])),top=models.slice(0,3),pairs={};
for(const m of top){pairs[m]=new Map();for(const r of inputs[m]){const a=keys.map(k=>num(r[k])),p=parse(r);if(valid(a)&&p&&valid(p))pairs[m].set(r.id,Math.abs(lor(a)-lor(p)));}}
const all=[...pairs.gpt4.keys()].filter(id=>top.every(m=>pairs[m].has(id)));
const dz=id=>{const a=keys.map(k=>num(base.get(id)[k]));return a[0]===0&&a[2]===0;};
const da=id=>{const a=keys.map(k=>num(base.get(id)[k]));return a[0]===a[1]&&a[2]===a[3];};
const summary=(ids,ms)=>({n:ids.length,reports:new Set(ids.map(id=>base.get(id).pmcid)).size,mae:Object.fromEntries(ms.map(m=>[m,ids.length?ids.reduce((s,id)=>s+pairs[m].get(id),0)/ids.length:null]))});
const result={matched_all:summary(all,top),matched_no_double_zero:summary(all.filter(id=>!dz(id)),top),matched_no_double_extreme:summary(all.filter(id=>!dz(id)&&!da(id)),top),matched_double_zero:summary(all.filter(dz),top),individual:Object.fromEntries(top.map(m=>{const ids=[...pairs[m].keys()];return [m,{all:summary(ids,[m]),no_double_zero:summary(ids.filter(id=>!dz(id)),[m]),double_zero:summary(ids.filter(dz),[m])}]}))};
const chunks=inputs.olmo7B.filter(r=>r.is_chunked),mismatch=chunks.filter(r=>r.output.split('\n---\n').length-1!==r.chunk_num_tokens.length);
result.olmo={chunked:chunks.length,mismatched:mismatch.length,extra_segment_counts:mismatch.map(r=>r.output.split('\n---\n').length-1-r.chunk_num_tokens.length),empty_segments:mismatch.map(r=>r.output.split('\n---\n').slice(0,-1).filter(s=>!s.trim()).length),segment_lengths:mismatch.map(r=>r.output.split('\n---\n').slice(0,-1).map(s=>s.length))};
console.log(JSON.stringify(result,null,2));
