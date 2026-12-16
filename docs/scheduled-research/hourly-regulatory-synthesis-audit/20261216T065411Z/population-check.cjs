// Independent arithmetic; not AllMeta. Run node population-check.cjs
const assert=require('node:assert/strict');
const rows=[['A prior Ig',165,322],['B prior Ig',96,221],['A prior Ig or corticosteroids',228,322],['B prior Ig or corticosteroids',143,221],['A no confirmed ECI prior Ig',68,165],['A confirmed ECI prior Ig',97,165],['A early discontinuation prior Ig',53,165],['A fewer than four doses prior Ig',42,165]];
const results=rows.map(([label,n,N])=>({label,n,N,percent: +(100*n/N).toFixed(4)}));
assert.equal(63+165+94,322);assert.equal(24+48+39,111);assert.equal(23+48+39,110);assert.equal(97+68,165);assert.equal((100*165/322).toFixed(1),'51.2');assert.equal((100*96/221).toFixed(1),'43.4');assert.equal((100*68/165).toFixed(0),'41');
console.log(JSON.stringify(results,null,2));
