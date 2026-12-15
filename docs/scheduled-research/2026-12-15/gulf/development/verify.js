const assert=require('node:assert'),els={},buttons=[];
let nums=[],ticksUI=[]
function el(id){return els[id]??={selectedIndex:0,value:id==='method'?'random':'',append(b){buttons.push(b)},set innerHTML(s){this.s=s;if(id==='scenario')this.value='CV death phase 3 only';if(id==='choice')this.value=s.match(/value="(\d+)"/)[1];if(id==='fields')nums=Array.from(s.matchAll(/value="(\d+)"/g),m=>({valueAsNumber:+m[1]}));if(id==='checks')ticksUI=Array.from(s.matchAll(/checkbox/g),()=>({checked:false}))},get innerHTML(){return this.s||''}}}
let document={getElementById:el,querySelectorAll:s=>s.startsWith('.')?ticksUI:nums,createElement:()=>({click(){}})}
eval(require('fs').readFileSync('full.js','utf8'))
assert(el('result').textContent.includes('0.897'));assert.equal(nums.length,4);assert.equal(buttons.length,11)
ticksUI[0].checked=true;nums[0].valueAsNumber=0;el('fields').oninput();assert(ticksUI[0].disabled&&!ticksUI[0].checked);assert.equal(el('result').textContent,'Check counts')
el('reset').onclick();assert.equal(nums[0].valueAsNumber,414)
for(const i of [1,3,5,7,8,9,10,11])for(const method of ['random','fixedMH','modifiedHK']){el('choice').value=i;el('method').value=method;el('choice').onchange();assert.match(el('result').textContent,/^RR 0\.\d{3}/)}
console.log('24 scenario controls, invalidation, reset and export button count passed')
