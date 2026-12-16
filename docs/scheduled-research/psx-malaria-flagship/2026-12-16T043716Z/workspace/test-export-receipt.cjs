const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),{webcrypto,createHash}=require('node:crypto');
const code=fs.readFileSync(__dirname+'/export-receipt.js','utf8');
function setup(crypto=webcrypto,failClick=false){
 let blob,clicks=0,removed=0,revoked=0;const receipt={textContent:''};
 const anchor={click(){if(failClick)throw Error('click failed');clicks++},remove(){removed++}};
 const ctx=vm.createContext({crypto,TextEncoder,Uint8Array,Blob,URL:{createObjectURL(b){blob=b;return 'blob:fixture'},revokeObjectURL(){revoked++}},document:{createElement(){return anchor},body:{append(){}}},setTimeout(fn){fn()}});
 vm.runInContext(code,ctx);return {run:(p)=>ctx.downloadReviewHistory(p,'psx-malaria-first-review.json',receipt),receipt,anchor,stats:()=>({blob,clicks,removed,revoked})};
}
test('exact Unicode UTF-8 Blob, MIME, name, byte count and independent SHA-256',async()=>{
 const f=setup(),p={reviewer:'Synthetic É reviewer',records:[{reason:'Synthetic α — 测试',decision:'unsure'}]};await f.run(p);const s=f.stats(),bytes=Buffer.from(await s.blob.arrayBuffer());
 assert.deepEqual(bytes,Buffer.from(JSON.stringify(p,null,2)+'\n'));assert.equal(s.blob.type,'application/json');assert.equal(f.anchor.download,'psx-malaria-first-review.json');assert.match(f.receipt.textContent,new RegExp(`${bytes.length} bytes · SHA-256 ${createHash('sha256').update(bytes).digest('hex')}`));assert.match(f.receipt.textContent,/not scientific validation, human sign-off or submission/);assert.deepEqual([s.clicks,s.removed,s.revoked],[1,1,1]);
});
test('missing crypto fails before creating a Blob or download',async()=>{const f=setup(null);await assert.rejects(f.run({}),/SHA-256 unavailable/);assert.equal(f.stats().blob,undefined);assert.equal(f.receipt.textContent,'')});
test('click failure does not create receipt; cleanup still occurs',async()=>{const f=setup(webcrypto,true);await assert.rejects(f.run({}),/click failed/);assert.equal(f.receipt.textContent,'');assert.deepEqual([f.stats().removed,f.stats().revoked],[1,1])});
test('snapshot bytes do not change while async digest pending',async()=>{const f=setup(),p={records:[{reason:'before'}]};const pending=f.run(p);p.records[0].reason='after';await pending;assert.equal(JSON.parse(await f.stats().blob.text()).records[0].reason,'before')});
console.log('export-receipt.js SHA-256 '+createHash('sha256').update(code).digest('hex'));
