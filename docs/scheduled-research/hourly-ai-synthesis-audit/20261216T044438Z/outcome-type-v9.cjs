// Independent classification replay. Node: node outcome-type-v9.cjs OUTPUT.json METRICS.json
// Inputs from pinned source commit 1bc768d4d098c727c9866eeff909297c38a3e84c; no clinical source texts required.
const fs=require('node:fs');
function replay(rows, saved) {
 const labels=["binary","continuous","x"], matrix=labels.map(()=>[0,0,0]); let unknown=0, correct=0; const ids=new Set(), refs=[];
 for(const row of rows){const a=labels.indexOf(row.outcome_type); const ch=row.output.replaceAll("The answer is ","").replace(/[.()]/g,"").trimStart()[0];const p=ch==="A"?0:ch==="B"?1:2;if(a<0)throw Error("unknown reference label");matrix[a][p]++;unknown+=p===2&&a!==2?1:0;correct+=a===p?1:0;ids.add(row.id);refs.push([row.id,row.pmcid,row.outcome_type]);}
 const f1=labels.map((l,i)=>{const den=matrix[i].reduce((a,b)=>a+b,0)+matrix.reduce((a,r)=>a+r[i],0);return den?2*matrix[i][i]/den:0});
 const acc=correct/rows.length, refUnknown=matrix[2].reduce((a,b)=>a+b,0);const check=[acc-saved.exact_match_accuracy.total,acc-saved.partial_match_accuracy.partial_match_accuracy_1,unknown-saved.number_of_model_unknowns.total,refUnknown-saved.number_of_reference_unknowns.total,...f1.map((v,i)=>v-(saved.outcome_type_f_score.outcome_type[["f1_score_binary","f1_score_continuous","f1_score_unknown"][i]]??0))];
 return {n:rows.length,unique:ids.size,matrix,acc,unknown,correct,f1,coverage:1-unknown/rows.length,conditionalAccuracy:correct/(rows.length-unknown),maxDelta:Math.max(...check.map(Math.abs)),refs:refs.sort((a,b)=>a[0]-b[0])};
}
if(require.main===module){const r=replay(JSON.parse(fs.readFileSync(process.argv[2],'utf8')),JSON.parse(fs.readFileSync(process.argv[3],'utf8')));delete r.refs;console.log(JSON.stringify(r,null,2));}
module.exports=replay;
