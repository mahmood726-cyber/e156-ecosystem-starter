function rr(a,n,c,m){if(![a,n,c,m].every(Number.isInteger)||a<=0||c<=0||n<=0||m<=0||a>n||c>m)return null;const r=a/n/(c/m),s=Math.sqrt(1/a-1/n+1/c-1/m);return {rr:r,lo:Math.exp(Math.log(r)-1.95996398454*s),hi:Math.exp(Math.log(r)+1.95996398454*s),rd:100*(a/n-c/m)}}
const scenarios=[
  {
    "name": "Published SAE",
    "counts": [
      119,
      363,
      36,
      92
    ]
  },
  {
    "name": "Registry treatment-emergent SAE",
    "counts": [
      97,
      363,
      30,
      92
    ]
  },
  {
    "name": "Published any AE",
    "counts": [
      267,
      363,
      71,
      92
    ]
  },
  {
    "name": "Registry any TEAE",
    "counts": [
      240,
      363,
      66,
      92
    ]
  }
];
for(const s of scenarios) console.log(s.name,rr(...s.counts));
