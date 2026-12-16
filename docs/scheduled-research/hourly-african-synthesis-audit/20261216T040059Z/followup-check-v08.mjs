// Independent crude descriptive comparisons; no pooling across follow-up windows.
export function calc(a,n,c,m){const rr=(a/n)/(c/m),se=Math.sqrt(1/a-1/n+1/c-1/m);return {rr,lo:Math.exp(Math.log(rr)-1.95996398454*se),hi:Math.exp(Math.log(rr)+1.95996398454*se),difference_per1000:1000*(a/n-c/m)}}
const sets=[[21,"severe malaria",[13,14,15,20,31],"https://pmc.ncbi.nlm.nih.gov/articles/PMC9420828/","prior v07 Table 2 transcription"],[21,"overall SAE",[48,45,47,62,71],"https://pmc.ncbi.nlm.nih.gov/articles/PMC9420828/","Table 2"],[33,"severe malaria",[18,19,21,27,44],"https://doi.org/10.1093/infdis/jiae075","Table 2"],[50,"severe malaria",[29,22,25,31,51],"https://doi.org/10.1016/S2214-109X(25)00272-4","Table 2"],[50,"overall SAE",[73,65,64,84,92],"https://doi.org/10.1016/S2214-109X(25)00272-4","Table 2"]];
const n=[298,294,304,311,293];
export function run(){return sets.map(([months,outcome,a])=>({months,outcome,standard:calc(a[0],n[0],a[4],n[4]),combined:calc(a.slice(0,4).reduce((x,y)=>x+y,0),1207,a[4],293)}))}
console.log(JSON.stringify(run(),null,2));
