// LATA v5. Independent arithmetic, not AllMeta or adjusted models.
const data={
  "snapshot": {
    "lai": [
      1,
      223,
      11,
      235
    ],
    "oral": [
      8,
      226,
      7,
      241
    ]
  },
  "crossSection": {
    "lai": [
      1,
      233,
      1,
      235
    ],
    "oral": [
      12,
      222,
      7,
      241
    ]
  },
  "resistance": {
    "lai": {
      "tested": 2,
      "total": 2,
      "classes": [
        1,
        0,
        1,
        0
      ]
    },
    "oral": {
      "tested": 8,
      "total": 15,
      "classes": [
        0,
        1,
        2,
        0
      ]
    }
  }
};
function analyse(d){const rd=(a,n,b,m)=>100*(a/n-b/m);const rows={};for(const k of ["snapshot","crossSection"]){const {lai:a,oral:b}=d[k];if(a[0]+a[1]+a[2]!==a[3]||b[0]+b[1]+b[2]!==b[3])throw Error("count sum");const scenarios=[];for(let x=0;x<=a[2];x++)for(let y=0;y<=b[2];y++)scenarios.push(rd(a[0]+x,a[3],b[0]+y,b[3]));rows[k]={observedEventRisk:[100*a[0]/(a[0]+a[1]),100*b[0]/(b[0]+b[1])],observedRD:rd(a[0],a[0]+a[1],b[0],b[0]+b[1]),allRandomizedKnownEventRD:rd(a[0],a[3],b[0],b[3]),bounds:[Math.min(...scenarios),Math.max(...scenarios)],scenarios:scenarios.length,positiveScenarios:scenarios.filter(v=>v>0).length};if(Math.abs(rows[k].bounds[0]-rd(a[0],a[3],b[0]+b[2],b[3]))>1e-10||Math.abs(rows[k].bounds[1]-rd(a[0]+a[2],a[3],b[0],b[3]))>1e-10)throw Error("bound mismatch");}
const resistance=Object.fromEntries(Object.entries(d.resistance).map(([k,r])=>[k,{availability:100*r.tested/r.total,bounds:r.classes.map(c=>[100*c/r.total,100*(c+r.total-r.tested)/r.total])}]));return {rows,resistance};}
console.log(JSON.stringify(analyse(data),null,2));
