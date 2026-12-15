"use strict";
// PSX-MAL-01 study identity preflight; diagnostic only, never authorizes transfer.
// Registry alone is not a cohort key: DETECTIVE has two separately randomized stages.
// Canonical claims must be derived from a reviewed source map, not arbitrary user labels.
function preflight(rows, catalog) {
  const issues=[], seen=new Set(), occupied=new Map();
  const err=(id,reason)=>issues.push({id,reason});
  if(!Array.isArray(rows)||!rows.length||!catalog||typeof catalog!=="object")return {issues:[{id:null,reason:"missing selection or catalog"}],release_allowed:false,bus_export_allowed:false};
  let family=null;
  for(const id of rows) {
    if(typeof id!=="string"||!Object.hasOwn(catalog,id)){err(id,"unmapped record");continue}
    if(seen.has(id)){err(id,"duplicate record");continue} seen.add(id);
    const c=catalog[id];
    if(!Array.isArray(c.parents)||!c.parents.length||new Set(c.parents).size!==c.parents.length){err(id,"unresolved cohort identity");continue}
    for(const parent of c.parents){if(occupied.has(parent))err(id,"overlap with "+occupied.get(parent)+" in "+parent);else occupied.set(parent,id)}
    if(c.parents.length!==1||c.scope!=="whole")err(id,"not a standalone whole-cohort estimate");
    if(c.contrast!=="TQ300/PQ14low")err(id,"wrong or unresolved direct contrast");
    if(c.valid!==true)err(id,"reported estimate unsuitable or unverified");
    if(!c.family)err(id,"estimand family unresolved");
    else if(family===null)family=c.family;
    else if(family!==c.family)err(id,"mixed estimand family");
    if(c.measure==="HR"&&c.ci_level!==0.9755&&c.parents.includes("EFF"))err(id,"EFFORT final HR CI level mismatch");
  }
  return {issues,selection_structurally_clear:issues.length===0,release_allowed:false,bus_export_allowed:false,note:"Even a clear selection is not approval, evidence authentication or proof of compatibility."};
}
module.exports={preflight};
