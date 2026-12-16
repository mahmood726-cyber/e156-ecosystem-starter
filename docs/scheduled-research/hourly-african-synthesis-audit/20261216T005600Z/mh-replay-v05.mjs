// HOLD: independent formula replay; no human sign-off. Run node mh-replay-v05.mjs <forest-v02.csv>.
import {readFileSync} from 'node:fs';
function replay(csv) {
 const rows=csv.trim().split("\n").slice(1).map(x=>{let [outcome,report,a,n,c,m,figure,phase]=x.split(",");return {outcome,report,a:+a,n:+n,c:+c,m:+m,phase}});
 const sum=x=>x.reduce((a,b)=>a+b,0);
 function fit(rows,rr){
 let d=rows.map(({a,n,c,m})=>{let b=n-a,e=m-c;if(Math.min(a,b,c,e)===0){a+=.5;b+=.5;c+=.5;e+=.5;n+=1;m+=1}return {y:Math.log(rr?(a/n)/(c/m):a*e/(b*c)),v:rr?1/a-1/n+1/c-1/m:1/a+1/b+1/c+1/e,R:rr?a*m/(n+m):a*e/(n+m),S:rr?c*n/(n+m):b*c/(n+m)}});
 const w=d.map(x=>1/x.v), W=sum(w), mh=Math.log(sum(d.map(x=>x.R))/sum(d.map(x=>x.S))), iv=sum(d.map((x,i)=>w[i]*x.y))/W, Q=sum(d.map((x,i)=>w[i]*(x.y-mh)**2)), Qiv=sum(d.map((x,i)=>w[i]*(x.y-iv)**2)),df=d.length-1,t=Math.max(0,(Q-df)/(W-sum(w.map(x=>x*x))/W)),rw=d.map(x=>1/(x.v+t)),se=Math.sqrt(1/sum(rw)),y=sum(d.map((x,i)=>rw[i]*x.y))/sum(rw);
 return {k:d.length,n:sum(rows.map(x=>x.n)),m:sum(rows.map(x=>x.m)),estimate:Math.exp(y),lower:Math.exp(y-1.95996398454*se),upper:Math.exp(y+1.95996398454*se),Q,Qiv,tau2:t,I2:Math.max(0,100*(Q-df)/Q),y,se};
 }
 const results={};for(const outcome of ["SAE","Death","Convulsion","Severe malaria","Pneumonia"])results[outcome]=fit(rows.filter(x=>x.outcome===outcome),outcome==="SAE");
 for(const phase of ["II","III"])results["SAE "+phase]=fit(rows.filter(x=>x.outcome==="SAE"&&x.phase===phase),true);
 results["Fig3 omnibus (replay only; dependent outcomes)"]=fit(rows.filter(x=>x.outcome!=="SAE"),false);
 function subgroup(keys){let d=keys.map(x=>results[x]),w=d.map(x=>1/x.se**2),y=sum(d.map((x,i)=>w[i]*x.y))/sum(w);return sum(d.map((x,i)=>w[i]*(x.y-y)**2));}
 return {results,phaseQ:subgroup(["SAE II","SAE III"]),outcomeQ:subgroup(["Death","Convulsion","Severe malaria","Pneumonia"])};
}
console.log(JSON.stringify(replay(readFileSync(process.argv[2],'utf8')),null,2));
