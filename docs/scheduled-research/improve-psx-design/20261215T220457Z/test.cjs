const fs=require('fs'),assert=require('node:assert/strict')
const baseline=fs.readFileSync('../Vericiguat_Reconstruction_02.html','utf8')
const html=fs.readFileSync('index.html','utf8')
assert.equal(html.split('const data=')[1].split('function model')[0],baseline.split('const data=')[1].split('function model')[0])
const els={},buttons=[],dl=[],blobs=[]
let fields=[],ticksUI=[]
function el(id){return els[id]??={selectedIndex:0,dataset:{},value:id==='method'?'random':'',append(b){buttons.push(b)},set innerHTML(s){this.s=s;if(id==='scenario')this.value='CV death phase 3 only';if(id==='choice')this.value=s.match(/value="(\d+)"/)[1];if(id==='fields')fields=Array.from(s.matchAll(/<input [^>]*value="(\d+)"[^>]*>/g),m=>({valueAsNumber:+m[1],dataset:{},label:m[0],setAttribute(k,v){this[k]=v}}));if(id==='checks')ticksUI=Array.from(s.matchAll(/checkbox/g),()=>({checked:false}))},get innerHTML(){return this.s||''}}}
let document={getElementById:el,querySelectorAll:s=>s.startsWith('.')?ticksUI:fields,createElement:()=>({click(){dl.push([this.download,blobs[this.href]])}})}
let URL={createObjectURL(b){return blobs.push(b)-1},revokeObjectURL(){}}
eval(fs.readFileSync('full.js','utf8')+`
const reference=JSON.parse(files['results.json'])
for(const i of sc){
 el('choice').value=i;el('choice').onchange()
 assert.equal(fields.length,D[i].length*2)
 assert.equal(new Set(fields.map(x=>x.label)).size,fields.length)
 fields.forEach((x,k)=>{assert(x.label.includes(trialLabels[Math.floor(k/2)]+','));assert(x.label.includes(keys[i]));assert(x.label.includes('source '+x.valueAsNumber+' of '))})
 for(const method of ['random','fixedMH','modifiedHK']){
  el('method').value=method;el('method').onchange()
  assert.equal(el('result').textContent,'RR '+fmt(reference[keys[i]][method]))
  assert.equal(el('flag').dataset.state,'source')
 }
 for(let k=0;k<fields.length;k++){
  const input=fields[k],v=input.valueAsNumber
  input.valueAsNumber=v+1;el('fields').oninput()
  assert.equal(input.dataset.changed,'true');assert.equal(el('flag').dataset.state,'edited')
  assert.equal(fields.filter(x=>x.dataset.changed==='true').length,1)
  input.valueAsNumber=0;el('fields').oninput()
  assert.equal(input['aria-invalid'],'true');assert.equal(el('result').textContent,'Check counts')
  assert(ticksUI.every(t=>t.disabled&&!t.checked))
  input.valueAsNumber=v;el('fields').oninput()
  assert.equal(input['aria-invalid'],'false')
 }
 el('reset').onclick();assert.equal(el('flag').dataset.state,'source')
}
for(let b of buttons)b.onclick()
el('export').onclick()
assert.equal(dl.length,12)
Promise.all(dl.map(async ([name,blob])=>{let s=await blob.text();if(name==='psx-personal-review.json')assert.deepEqual(JSON.parse(s).log,{});else if(name==='review.json')assert.equal(JSON.parse(s).checks.filter(r=>r[1]).length,0);else assert.equal(s,files[name])})).then(()=>console.log('Original data intact. 24 estimates, all 38 source fields, invalidation and 12 download payloads passed.'))
`)
