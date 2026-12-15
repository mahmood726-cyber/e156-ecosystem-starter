'use strict';
const assert=require('node:assert/strict');
const crypto=require('node:crypto');
const {replay,append}=require('./replay-v0.2.cjs');
// Synthetic contract double, NOT the study's actual v0.1 module.
const hash=o=>crypto.createHash('sha256').update(JSON.stringify(o),'utf8').digest('hex');
const manifest={ids:['A']};
const base={reconcile:(a,b,m)=>({a,b,m,release:false}),appendAdjudication:(r,h,e)=>{
 if(!r.m.ids.includes(e.id)||e.reviewer==='Reviewer A'||e.release!==false||!e.reason||!['Include','Exclude','Unclear'].includes(e.decision)||(!e.inspected&&e.decision!=='Unclear')||(h.length&&h.at(-1).utc>e.utc))throw Error('semantic rejection');
 const body={id:e.id,reviewer:e.reviewer,decision:e.decision,reason:e.reason,inspected:e.inspected,utc:e.utc,release:false,seq:h.length+1,previous:h.at(-1)?.digest??null,reconciliation:hash(r)};
 return [...h,{...body,digest:hash(body)}];
}};
const p={id:'A',reviewer:'Reviewer C',decision:'Include',reason:'synthetic',inspected:true,utc:'2026-12-15T00:00:00.000Z',release:false};
const a=['Reviewer A'],b=['Reviewer B'];
const h=append(base,a,b,manifest,[],p).history;
const resign=(entry,patch)=>{const {digest,...body}={...entry,...patch};return {...body,digest:hash(body)}};
const checks=[['sha256 known vector',()=>assert.equal(crypto.createHash('sha256').update('abc').digest('hex'),'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad')],['valid replay',()=>assert.deepEqual(replay(base,a,b,manifest,h).history,h)],['valid append',()=>assert.equal(append(base,a,b,manifest,h,p).history.length,2)],['rehashed unknown candidate',()=>assert.throws(()=>replay(base,a,b,manifest,[resign(h[0],{id:'B'})]))],['rehashed original reviewer',()=>assert.throws(()=>replay(base,a,b,manifest,[resign(h[0],{reviewer:'Reviewer A'})]))],['rehashed inspection missing',()=>assert.throws(()=>replay(base,a,b,manifest,[resign(h[0],{inspected:false})]))],['rehashed invalid decision',()=>assert.throws(()=>replay(base,a,b,manifest,[resign(h[0],{decision:'Other'})]))],['rehashed blank reason',()=>assert.throws(()=>replay(base,a,b,manifest,[resign(h[0],{reason:''})]))],['rehashed extra field',()=>assert.throws(()=>replay(base,a,b,manifest,[resign(h[0],{extra:1})]))],['stale manifest',()=>assert.throws(()=>replay(base,a,b,{ids:['A','B']},h))],['stale binding on new inputs',()=>assert.throws(()=>replay(base,['Changed'],b,manifest,h))],['history limit',()=>assert.throws(()=>replay(base,a,b,manifest,Array(5001).fill(h[0])) )],['release stays blocked',()=>assert.equal(replay(base,a,b,manifest,h).release,false)]];
let results=checks.map(([name,test])=>{try{test();return {name,pass:true}}catch(e){return {name,pass:false,error:e.message}}});console.log(JSON.stringify({node:process.version,scope:'synthetic contract double; actual Node SHA256; not v0.1 integration or browser',results},null,2));if(results.some(x=>!x.pass))process.exitCode=1;
