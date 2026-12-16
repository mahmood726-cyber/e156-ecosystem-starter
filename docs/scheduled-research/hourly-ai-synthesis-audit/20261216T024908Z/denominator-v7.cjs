// Independent denominator and chunk-delimiter diagnostics; node denominator-v7.cjs <checkout>
const fs=require('node:fs'),path=require('node:path');
const models=['gpt4','gpt35','mistral7B','biomistral','gemma7B','olmo7B','alpaca13B','pmc-llama'];
const keys=['intervention_events','intervention_group_size','comparator_events','comparator_group_size'];
const read=(p)=>JSON.parse(fs.readFileSync(path.join(process.argv[2],p),'utf8'));
const num=v=>typeof v==='number'?v:typeof v==='string'&&/^[+-]?\d+$/.test(v.replace(/,/g,'').trim())?Number(v.replace(/,/g,'')):null;
const valid=a=>a.every(Number.isInteger)&&a[0]>=0&&a[2]>=0&&a[1]>0&&a[3]>0&&a[0]<=a[1]&&a[2]<=a[3];
const inputs=m=>read('evaluation/outputs/binary_outcomes/'+m+'_binary_outcomes_test_output.json');
const rows=inputs('gpt4'),eligible=rows.filter(r=>valid(keys.map(k=>num(r[k])))),strict=rows.filter(r=>valid(keys.map(k=>r[k])));
console.log({total:rows.length,strict:strict.length,normalized:eligible.length,recovered:eligible.filter(r=>!valid(keys.map(k=>r[k]))).map(r=>r.id),doubleZero:eligible.filter(r=>num(r.intervention_events)===0&&num(r.comparator_events)===0).map(r=>r.id)});
for(const m of models){const a=inputs(m),s=read('evaluation/metrics/binary_outcomes/'+m+'_binary_outcomes_test_output_metrics.json'),ch=a.filter(r=>r.is_chunked);console.log({m,coverage:s.percentage_of_computable_instances,impliedNumerator:s.percentage_of_computable_instances*eligible.length,chunked:ch.length,missingTrailingDelimiter:ch.filter(r=>!r.output.endsWith('\n---\n')).length,mismatches:ch.filter(r=>r.output.split('\n---\n').length-1!==r.chunk_num_tokens.length).map(r=>({id:r.id,expected:r.chunk_num_tokens.length,segments:r.output.split('\n---\n').length-1}))});}
