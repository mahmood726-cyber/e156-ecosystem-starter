import { classifyRecords } from './discovery.mjs';
import assert from 'node:assert/strict';
const fixture=[{"doi":"https://doi.org/10.9999/test-a","onlineDate":"2026-12-04"},{"doi":"10.9999/TEST-A","pmid":"123","onlineDate":"2026-12-04"},{"pmid":"123","doi":"10.9999/test-b","onlineDate":"2026-12-04"},{"doi":"10.9999/old","onlineDate":"2026-10-11","issueDate":"2026-12-10"},{"doi":"10.9999/new","onlineDate":"2026-12-12"},{"doi":"10.9999/undated","onlineDate":"2026-02-30"}];
const output=classifyRecords(fixture,'2026-12-03','2026-12-16');
assert.equal(output.length,4);
assert.deepEqual(output.map(x=>x.status),['identity_or_date_hold','outside_online_window','discovery_only','identity_or_date_hold']);
assert.ok(output.every(x=>x.clearance===false));
console.log('Synthetic checks passed');
