/* Independent executable arithmetic; no AllMeta; no pooling. */
const rows=[
  [
    "ICE historical experienced placebo",
    0,
    12,
    0,
    24,
    "https://pubmed.ncbi.nlm.nih.gov/18178525/",
    "FDA statistical review p12; rounded whole percentage"
  ],
  [
    "FDA primary",
    15,
    15,
    79.61,
    100,
    "https://www.fda.gov/media/175889/download#page=17",
    "Table 4"
  ],
  [
    "FDA combined",
    17,
    18,
    74.24,
    99.01,
    "https://www.fda.gov/media/175889/download#page=17",
    "Table 4"
  ],
  [
    "FDA composite combined",
    18,
    18,
    82.41,
    100,
    "https://www.fda.gov/media/175889/download#page=18",
    "Table 5"
  ],
  [
    "Journal primary",
    16,
    16,
    80.6,
    100,
    "https://pubmed.ncbi.nlm.nih.gov/40247653/",
    "Abstract"
  ],
  [
    "Journal combined",
    19,
    20,
    76.4,
    99.1,
    "https://pubmed.ncbi.nlm.nih.gov/40247653/",
    "Abstract; numerator inferred from 95% of 20"
  ]
];
function replay(rows){const z=1.959963984540054;return rows.map(([label,x,n,L,U,url,locator],i)=>{const p=x/n,d=1+z*z/n,m=(p+z*z/(2*n))/d,w=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d,lo=Math.max(0,100*(m-w)),hi=Math.min(100,100*(m+w)),tol=i===0?.5:i<4?.005:.05;return {label,x,n,rate:100*p,lo,hi,compatible:Math.abs(lo-L)<=tol+1e-9&&Math.abs(hi-U)<=tol+1e-9,url,locator}})}
const result=replay(rows);const cp=100*Math.pow(.025,1/15);if(!result.every(x=>x.compatible)||Math.abs(cp-78.20)>.005)throw Error('check failed');console.log(JSON.stringify({rows:result,exactSensitivity:{lo:cp,hi:100}},null,2));
