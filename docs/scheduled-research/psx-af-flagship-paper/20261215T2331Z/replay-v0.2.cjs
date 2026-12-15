'use strict';
const {isDeepStrictEqual}=require('node:util');
// The caller supplies a pinned, independently trusted manifest and v0.1 module.
// A hash binds bytes; it does not authenticate a human reviewer.
function replay(base, first, second, trustedManifest, history) {
  if (!Array.isArray(history) || history.length>5000) throw Error('Invalid history size');
  const result=base.reconcile(first,second,trustedManifest);
  let validated=[];
  for (const entry of history) {
    // Re-run the full original semantic checks for EACH historical entry,
    // then compare all fields including the regenerated digest and binding.
    const next=base.appendAdjudication(result,validated,entry);
    if (!isDeepStrictEqual(next.at(-1),entry)) throw Error('History differs from semantic replay');
    validated=next;
  }
  return {result,history:validated,release:false};
}
function append(base,first,second,trustedManifest,history,proposal) {
  const checked=replay(base,first,second,trustedManifest,history);
  return {...checked,history:base.appendAdjudication(checked.result,checked.history,proposal)};
}
module.exports={replay,append};
