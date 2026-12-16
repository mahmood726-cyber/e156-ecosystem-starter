'use strict';
const fs=require('node:fs');
const crypto=require('node:crypto');
const payload={schema:'psx-malaria-review-history-v0.2',protocol:'v1.0',ledger_blob:'SYNTHETIC-NOT-VALID',reviewer:'SYNTHETIC TEST ONLY',role:'first',exported_at:'2026-12-16T08:32:11.000Z',records:[],status:'synthetic fixture — not a human decision; no final approval'};
// Exact encoding expression used by downloadReviewHistory in workspace v0.3/v0.4.
const bytes=new TextEncoder().encode(JSON.stringify(payload,null,2)+"\n");
fs.writeFileSync('synthetic-source-payload.json',bytes);
console.log(JSON.stringify({byte_count:bytes.byteLength,sha256:crypto.createHash('sha256').update(bytes).digest('hex')}));
