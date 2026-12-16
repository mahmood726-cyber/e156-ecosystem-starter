import assert from 'node:assert/strict';
import { assessGate } from './clearance-gate.mjs';
const complete={"suppressionRegisterComplete":true,"allAuthorsChecked":true,"historicalMailComplete":true,"crossCampaignDedupComplete":true,"protocolTimestamped":true,"suppressed":false,"duplicate":false};
assert.equal(assessGate(complete).eligibleForManualSelection,true);
assert.equal(assessGate(complete).releaseAuthorized,false);
for(const k of Object.keys(complete)){const incomplete={...complete};delete incomplete[k];assert.equal(assessGate(incomplete).eligibleForManualSelection,false,k)}
assert.equal(assessGate({...complete,suppressed:true}).eligibleForManualSelection,false);
assert.equal(assessGate({...complete,duplicate:true}).eligibleForManualSelection,false);
assert.equal(assessGate({...complete,historicalMailComplete:"true"}).eligibleForManualSelection,false);
assert.equal(assessGate(null).eligibleForManualSelection,false);
