// PSX-TB-01: bounded sensitivity, not an observed trial estimate.
export function bounds(e,n,c,m,a,b){
 if (![e,n,c,m,a,b].every(Number.isSafeInteger)||n<=0||m<=0||e<0||c<0||e>n||c>m||a<0||b<0||n+a>100000||m+b>100000||a*b>1000000) throw Error("invalid counts");
 return {min:e/(n+a)-(c+b)/(m+b),max:(e+a)/(n+a)-c/(m+b),observed:e/n-c/m};
}
export function scenarios(e,n,c,m,a,b){
 const r=bounds(e,n,c,m,a,b), rows=[];
 for(let x=0;x<=a;x++)for(let y=0;y<=b;y++)rows.push({experimentalAssumedEvents:x,controlAssumedEvents:y,rd:(e+x)/(n+a)-(c+y)/(m+b)});
 return {r,rows};
}
export function check(){
 const s=scenarios(16,137,56,137,1,6), t=scenarios(16,137,56,137,14,15);
 const tests=[]; const ok=(name,pass)=>{tests.push({name,pass:!!pass});if(!pass)throw Error(name)};
 for(const [label,z] of [["mITT",s],["randomized",t]]){
 ok(label+" min enumeration",Math.abs(z.r.min-Math.min(...z.rows.map(x=>x.rd)))<1e-12);
 ok(label+" max enumeration",Math.abs(z.r.max-Math.max(...z.rows.map(x=>x.rd)))<1e-12);
 ok(label+" bounds ordered",z.r.min<=z.r.max);
 ok(label+" all scenarios negative",z.rows.every(x=>x.rd<0));
 }
 ok("mITT 14 scenarios",s.rows.length===14);
 ok("randomized 240 scenarios",t.rows.length===240);
 ok("no missing returns observed",bounds(1,10,2,10,0,0).min===bounds(1,10,2,10,0,0).observed);
 for(const args of [[-1,10,1,10,0,0],[11,10,1,10,0,0],[1,0,1,10,0,0],[1,10,1,10,0.5,0],[1,10,1,10,0,-1]]){let caught=false;try{bounds(...args)}catch{caught=true}ok("reject "+args.join(","),caught)}
 return {tests,mITT:s,randomized:t};
}
