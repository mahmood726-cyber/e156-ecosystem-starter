// Independent restricted parser replay. node binary-audit-v6.cjs <source checkout>
// Source revision 1bc768d4d098c727c9866eeff909297c38a3e84c. No article access or model inference.
const fs=require('node:fs'),path=require('node:path');
const models=['gpt4','gpt35','mistral7B','biomistral','gemma7B','olmo7B','alpaca13B','pmc-llama'];
const keys=['intervention_events','intervention_group_size','comparator_events','comparator_group_size'];
const mean=a=>a.length?a.reduce((s,v)=>s+v,0)/a.length:null;
const se=(a,d=0)=>a.length>d?Math.sqrt(a.reduce((s,v)=>s+(v-mean(a))**2,0)/(a.length-d)/a.length):null;
const norm=v=>v===''||v===null||v==='x'?'x':v;
const num=v=>typeof v==='number'&&Number.isInteger(v);
const valid=a=>a.every(num)&&a[0]>=0&&a[2]>=0&&a[1]>0&&a[3]>0&&a[0]<=a[1]&&a[2]<=a[3];
function parse(r){
 if(r.is_chunked||typeof r.output!=='string')return null;
 const s=r.output.trim().replace(/^\x60\x60\x60(?:yaml)?\s*\n/i,'').replace(/\n?\x60\x60\x60\s*$/,'').trim();
 const m=s.match(/^intervention:\s*\n\s*events:\s*(\d+|x)\s*\n\s*group_size:\s*(\d+|x)\s*\n\s*comparator:\s*\n\s*events:\s*(\d+|x)\s*\n\s*group_size:\s*(\d+|x)\s*$/i);
 return m?m.slice(1).map(v=>v.toLowerCase()==='x'?'x':Number(v)):null;
}
const lor=a=>Math.log((a[0]+.5)/(a[1]-a[0]+.5))-Math.log((a[2]+.5)/(a[3]-a[2]+.5));
const inputs={},saved={};
for(const m of models){const p=m+'_binary_outcomes_test_output';inputs[m]=JSON.parse(fs.readFileSync(path.join(process.argv[2],'evaluation/outputs/binary_outcomes',p+'.json'),'utf8'));saved[m]=JSON.parse(fs.readFileSync(path.join(process.argv[2],'evaluation/metrics/binary_outcomes',p+'_metrics.json'),'utf8'));}
const base=new Map(inputs.gpt4.map(r=>[r.id,r])),out={},pairs={};
for(const [model,rows] of Object.entries(inputs)){
 const ids=new Set(rows.map(r=>r.id));let drift=0,invalidRef=0,invalidPred=0,parsed=0,exact=0,fields=0,unknownRef=0,refValid=0;const rec=new Map(),invalidIds=[];
 for(const r of rows){const b=base.get(r.id),a=keys.map(k=>norm(r[k]));
 if(!b||['pmcid','outcome','intervention','comparator',...keys].some(k=>r[k]!==b[k]))drift++;
 unknownRef+=a.filter(v=>v==='x').length;
 if(valid(a))refValid++;else if(a.every(num))invalidRef++;
 const p=parse(r);if(!p)continue;parsed++;
 const n=a.filter((v,i)=>v===p[i]).length;fields+=n;exact+=Number(n===4);
 if(p.every(num)&&!valid(p)){invalidPred++;invalidIds.push(r.id);}
 if(valid(a)&&valid(p))rec.set(r.id,lor(a)-lor(p));
 }
 pairs[model]=rec;const res=[...rec.values()],abs=res.map(Math.abs),s=saved[model];
 out[model]={rows:rows.length,unique_ids:ids.size,unique_reports:new Set(rows.map(r=>r.pmcid)).size,missing_ids:[...base.keys()].filter(k=>!ids.has(k)).length,extra_ids:[...ids].filter(k=>!base.has(k)).length,reference_drift:drift,invalid_numeric_reference:invalidRef,unknown_reference_fields:unknownRef,valid_reference_rows:refValid,chunked:rows.filter(r=>r.is_chunked).length,strict_parsed:parsed,strict_exact_rows:exact,strict_matching_fields:fields,strict_invalid_numeric_predictions:invalidPred,invalid_prediction_ids:invalidIds,strict_computable_pairs:res.length,strict_mae:mean(abs),strict_signed_se_population:se(res),strict_absolute_se_population:se(abs),strict_absolute_se_sample:se(abs,1),saved_exact:s.exact_match_accuracy.total,saved_coverage:s.percentage_of_computable_instances,saved_mae:s.point_estimates.log_odds_ratio.mean_absolute_error,saved_se:s.point_estimates.log_odds_ratio.standard_error_of_mae};
}
const top=['gpt4','gpt35','mistral7B'],common=[...pairs.gpt4.keys()].filter(id=>top.every(m=>pairs[m].has(id))),all=[...pairs.gpt4.keys()].filter(id=>models.every(m=>pairs[m].has(id)));
console.log(JSON.stringify({models:out,common_three:{n:common.length,unique_reports:new Set(common.map(id=>base.get(id).pmcid)).size,mae:Object.fromEntries(top.map(m=>[m,mean(common.map(id=>Math.abs(pairs[m].get(id))))]))},common_all_eight_strict:{n:all.length}},null,2));
