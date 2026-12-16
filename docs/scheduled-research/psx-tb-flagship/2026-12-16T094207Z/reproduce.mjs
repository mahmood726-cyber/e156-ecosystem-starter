// Diagnostic only; no clinical transfer.
export function reproduce(r){
 const hold=reason=>({status:"HOLD",reason,clinicalTransfer:false});
 if(!r||![r.x,r.n,r.y,r.m].every(Number.isSafeInteger)||r.n<=0||r.m<=0||r.x<=0||r.y<=0||r.x>=r.n||r.y>=r.m)return hold("unsupported boundary or invalid counts");
 const z=r.level===96.6?2.1200716897421508:r.level===95?1.959963984540054:null;
 if(z===null||!["confirmatory","confirmatory sensitivity","post hoc"].includes(r.role)||(r.role==="post hoc"?r.level!==95:r.level!==96.6))return hold("role/CI level mismatch");
 if(r.family!=="NCT02589782"||r.week!==72||r.control!=="SoC"||r.outcome!=="unfavorable composite"||!r.sourceVersion||!r.locator)return hold("semantic fields missing or incompatible");
 const p=r.x/r.n,q=r.y/r.m,rd=p-q,se=Math.sqrt(p*(1-p)/r.n+q*(1-q)/r.m),rr=p/q,logse=Math.sqrt(1/r.x-1/r.n+1/r.y-1/r.m);
 const values=[100*rd,100*(rd-z*se),100*(rd+z*se),rr,Math.exp(Math.log(rr)-z*logse),Math.exp(Math.log(rr)+z*logse)];
 const digits=[1,1,1,2,2,2], rounded=values.map((v,i)=>Number(v.toFixed(digits[i])));
 const match=Array.isArray(r.reported)&&r.reported.length===6&&rounded.every((v,i)=>v===r.reported[i]);
 return {status:match?"arithmetic-match-only":"HOLD",values,rounded,match,seRD:se,seLogRR:logse,clinicalTransfer:false};
}
export function stage(rs){
 if(!Array.isArray(rs)||rs.length===0)return {status:"HOLD",reason:"empty",clinicalTransfer:false};
 const unique=new Set(rs.map(r=>r?.id));
 if(unique.size!==rs.length)return {status:"HOLD",reason:"duplicate result",clinicalTransfer:false};
 const families=new Set(rs.map(r=>r?.family));
 if(families.size!==rs.length)return {status:"HOLD",reason:"same trial family; never independent contrasts",clinicalTransfer:false};
 return {status:"HOLD",reason:"no clinical authorization in diagnostic module",clinicalTransfer:false};
}
