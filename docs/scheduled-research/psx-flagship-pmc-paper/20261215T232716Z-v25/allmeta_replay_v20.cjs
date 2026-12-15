// Run the exact retrieved AllMeta core; never substitute a different revision silently.
// Usage: node allmeta_replay_v20.cjs path/to/ma-core.js
const fs=require('node:fs'), crypto=require('node:crypto'), vm=require('node:vm'), path=require('node:path');
const root=__dirname, receipt=JSON.parse(fs.readFileSync(path.join(root,'allmeta_core_receipt_v20.json'),'utf8'));
const file=process.argv[2]; if(!file)throw new Error('Exact GitHub blob source file required; see allmeta_core_v20.md');
const bytes=fs.readFileSync(file);const hash=crypto.createHash('sha1').update(`blob ${bytes.length}\0`).update(bytes).digest('hex');
if(hash!==receipt.blob_sha)throw new Error(`Wrong Git blob: ${hash}`);
const input=JSON.parse(fs.readFileSync(path.join(root,'allmeta_PROVISIONAL_import.json'),'utf8'));
if(input._schema!=='ma-studies-v1'||input.studies.length!==receipt.trial_inputs.length)throw new Error('Wrong study bus schema or length');
const rows=input.studies.map((s,i)=>{
 const [name,h,l,u]=receipt.trial_inputs[i]; const se=Math.log(u/l)/(2*1.959963984540054);
 if(s.label!==name+' [PROVISIONAL]'||Math.abs(s.est-Math.log(h))>1e-12||Math.abs(s.se-se)>1e-12)throw new Error('Input mismatch');
 return {name,y:s.est,v:s.se*s.se};
});
const sandbox={module:{exports:{}}};vm.createContext(sandbox);new vm.Script(bytes.toString('utf8'),{filename:'ma-core.js'}).runInContext(sandbox,{timeout:10000});
function fit(data){return Object.fromEntries(Object.entries(receipt.methods).map(([name,opts])=>{
 const r=sandbox.module.exports.pool(data.map(d=>d.y),data.map(d=>d.v),opts);
 return [name,{HR:[r.mu,r.ciLo,r.ciHi].map(Math.exp),tau2:r.tau2,Q:r.Q,I2:r.I2}];
}));}
const output={blob_sha:hash,full:fit(rows),leave_one_out:Object.fromEntries(rows.map(r=>[r.name,fit(rows.filter(x=>x!==r))]))};
for(const [scope,got,want] of [['full',output.full,receipt.full],...Object.keys(output.leave_one_out).map(n=>[n,output.leave_one_out[n],receipt.leave_one_out[n]])]){
 for(const method of Object.keys(receipt.methods)){const a=got[method],b=want[method];for(const [x,y] of [...a.HR.map((x,i)=>[x,b.HR[i]]),...['tau2','Q','I2'].map(k=>[a[k],b[k]])])if(!Number.isFinite(x)||Math.abs(x-y)>1e-9*Math.max(1,Math.abs(y)))throw new Error('Receipt mismatch: '+scope+'/'+method);}
}
console.log(JSON.stringify(output,null,2));
