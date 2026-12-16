const fs=require('node:fs');
const rows=fs.readFileSync(__dirname+'/figure1.csv','utf8').trim().split('\n').slice(1).map(l=>{const [panel,arm,version,m,r,e]=l.split(',');return {panel,arm,version,month:+m,risk:+r,events:+e}});
const compare=(rows,panel,arm,month)=>{
 const a=rows.find(r=>r.panel===panel&&r.arm===arm&&r.month===month&&r.version==="original"),b=rows.find(r=>r.panel===panel&&r.arm===arm&&r.month===month&&r.version==="corrected");
 if(!a||!b)throw Error("No common timepoint; do not compare unequal months");
 return {panel,arm,month,risk_delta:b.risk-a.risk,event_delta:b.events-a.events};
};
const validate=(rows)=>{
 const result=[];
 for(const panel of ["C","D"])for(const arm of ["vericiguat","placebo"])for(const version of ["original","corrected"]){
 const r=rows.filter(x=>x.panel===panel&&x.arm===arm&&x.version===version);
 const expected=version==="original"?[0,5,10,15,20,25,30]:[0,4,8,12,16,20,24,28];
 if(JSON.stringify(r.map(x=>x.month))!==JSON.stringify(expected)||r[0].risk!==(arm==="vericiguat"?3053:3052)||r[0].events!==0||r.some((x,i)=>!Number.isInteger(x.risk)||!Number.isInteger(x.events)||x.risk<0||x.events<0||(i>0&&(x.risk>r[i-1].risk||x.events<r[i-1].events))))throw Error("invalid series");
 result.push({panel,arm,version,status:"pass"});}
 return result;
};
console.log(JSON.stringify({series_checks:validate(rows),common_time_checks:['C','D'].flatMap(p=>['vericiguat','placebo'].flatMap(a=>[0,20].map(m=>compare(rows,p,a,m))))},null,2));
for(const m of [5,28,30]){let rejected=false;try{compare(rows,'C','vericiguat',m)}catch(e){rejected=true}if(!rejected)throw Error('guard failed')}
