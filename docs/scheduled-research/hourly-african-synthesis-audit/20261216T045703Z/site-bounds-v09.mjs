// Independent logical bounds; not a statistical CI or corrected estimate.
function bounds(){
 const count=(p,n)=>Array.from({length:n+1},(_,x)=>x).filter(x=>Math.abs(100*x/n-p)<.05);
 const a=count(14.4,90),b=count(24.4,90),c=count(13.3,45),d=count(15.6,45);
 if(JSON.stringify([a,b,c,d])!=="[[13],[22],[6],[7]]") throw Error("rounding");
 const pairs=[];
 for(let x=0;x<=45;x++)for(let y=x;y<=45;y++)if(13-x>=0&&13-x<=45&&22-y>=13-x&&22-y<=45)pairs.push([x,y]);
 const rows=[0,1].map((i)=>{let ns=pairs.map(p=>p[i]),min=Math.min(...ns),max=Math.max(...ns),control=[6,7][i];return {month:[10,19][i],vaccine_site_denominator:45,control_denominator:45,control_events:control,possible_vaccine_events:[min,max],RR_bounds:[min/control,max/control],RD_per_1000_bounds:[(min-control)*1000/45,(max-control)*1000/45]}});
 if(pairs.length!==140||rows[0].possible_vaccine_events[1]!==13||rows[1].possible_vaccine_events[1]!==22)throw Error("bounds");
 return {inferred_aggregate_counts:[13,22,6,7],feasible_joint_allocations:pairs.length,rows,interpretation:"Logical identification bounds, not confidence intervals or estimated effects; assume 45 exposed children per site and cumulative person-level counts."};
}
console.log(JSON.stringify(bounds(),null,2));
