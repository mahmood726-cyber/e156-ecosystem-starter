/** PSX-MAL-01 proposal reconciliation; new integration code. No scientific release authority. */
export function reconcile(ledger, ledgerBlob, exports, adjudication=null) {
  // Pure validation: caller must verify ledgerBlob against actual bytes.
  const fail=m=>{throw new Error(m)};
  const norm=s=>typeof s==="string"?s.normalize("NFKC").trim().replace(/\s+/gu," ").toLowerCase():"";
  const timestamp=s=>typeof s==="string"&&/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z$/.test(s)&&Number.isFinite(Date.parse(s))&&new Date(s).toISOString()===s;
  const hash=s=>typeof s==="string"&&/^[a-f0-9]{64}$/.test(s);
  const canonical=v=>JSON.stringify(v, Object.keys(v).sort());
  const equal=(a,b)=>canonical(a)===canonical(b);
  const choices=new Set(["agree","disagree","unsure"]);
  if(!/^[a-f0-9]{40}$/.test(ledgerBlob)||ledger.schema!=="psx-malaria-source-ledger-v0.2"||ledger.protocol!=="v1.0"||!Array.isArray(ledger.items)||!ledger.items.length||!Array.isArray(exports))fail("Invalid ledger or input");
  const items=new Map();
  for(const i of ledger.items){if(typeof i.id!=="string"||!i.id||items.has(i.id)||!(i.source_document_sha256===null||hash(i.source_document_sha256)))fail("Invalid ledger item");items.set(i.id,i)}
  const names=new Map(), latest={first:new Map(),second:new Map()}, history=new Map();
  for(const e of exports){
    if(!e||e.schema!=="psx-malaria-review-history-v0.2"||e.ledger_blob!==ledgerBlob||e.protocol!==ledger.protocol||!["first","second"].includes(e.role)||!norm(e.reviewer)||!timestamp(e.exported_at)||!Array.isArray(e.records)||!e.records.length)fail("Invalid or stale export");
    const n=norm(e.reviewer);if(names.has(e.role)&&names.get(e.role)!==n)fail("More than one person for a reviewer role");
    names.set(e.role,n);
    for(const r of e.records){
      if(!r||r.role!==e.role||r.reviewer!==e.reviewer||r.ledger_blob!==ledgerBlob||r.protocol!==ledger.protocol||!items.has(r.item_id)||!choices.has(r.decision)||typeof r.reason!=="string"||(r.decision!=="agree"&&!r.reason.trim())||!timestamp(r.timestamp)||r.timestamp>e.exported_at||r.source_document_sha256!==items.get(r.item_id).source_document_sha256||r.status!=="proposal check only; adjudication pending")fail("Malformed, stale or unsupported review record");
      // Retain only the declared fields, not arbitrary nested properties.
      const row={item_id:r.item_id,reviewer:r.reviewer,role:r.role,decision:r.decision,reason:r.reason,timestamp:r.timestamp,protocol:r.protocol,ledger_blob:r.ledger_blob,source_document_sha256:r.source_document_sha256,status:r.status};
      const key=JSON.stringify([r.role,r.item_id,r.timestamp]);if(history.has(key)&&!equal(history.get(key),row))fail("Conflicting same-time review records");
      history.set(key,row);const prev=latest[r.role].get(r.item_id);if(!prev||row.timestamp>prev.timestamp)latest[r.role].set(r.item_id,row);
    }
  }
  if(names.has("first")&&names.get("first")===names.get("second"))fail("Same normalized name in both independent roles");
  const adjudicated=new Map();
  if(adjudication!==null){
    const a=adjudication;
    if(!a||a.schema!=="psx-malaria-adjudication-v0.1"||a.ledger_blob!==ledgerBlob||a.protocol!==ledger.protocol||!norm(a.reviewer)||[...names.values()].includes(norm(a.reviewer))||!timestamp(a.exported_at)||!Array.isArray(a.records)||!a.records.length)fail("Invalid adjudicator or stale adjudication");
    for(const r of a.records){
      if(!r||!items.has(r.item_id)||adjudicated.has(r.item_id)||!choices.has(r.decision)||typeof r.reason!=="string"||!r.reason.trim()||!timestamp(r.timestamp)||r.timestamp>a.exported_at)fail("Invalid adjudication row");
      const first=latest.first.get(r.item_id),second=latest.second.get(r.item_id);
      if(!first||!second||(first.decision===second.decision&&first.decision!=="unsure")||!r.first||!r.second||!equal(first,r.first)||!equal(second,r.second)||r.timestamp<first.timestamp||r.timestamp<second.timestamp)fail("Adjudication not bound to current conflicting/unsure reviews");
      adjudicated.set(r.item_id,{item_id:r.item_id,reviewer:a.reviewer,decision:r.decision,reason:r.reason,timestamp:r.timestamp,first,second});
    }
  }
  const rows=[],tasks=[];
  for(const [id,item] of items){
    const first=latest.first.get(id)||null,second=latest.second.get(id)||null,a=adjudicated.get(id)||null;
    let state="awaiting_two_reviews";
    if(first&&second){
      if(first.decision===second.decision&&first.decision==="agree")state="two_agree";
      else if(first.decision===second.decision&&first.decision==="disagree")state="proposal_rejected_revision_required";
      else if(a)state=a.decision==="agree"?"adjudicator_agrees":a.decision==="disagree"?"proposal_rejected_revision_required":"adjudication_unsure";
      else {state="needs_adjudication";tasks.push({item_id:id,field:item.field,trial:item.trial,first,second})}
    }
    const consensus=["two_agree","adjudicator_agrees"].includes(state);
    const sourcePinned=hash(item.source_document_sha256);
    rows.push({item_id:id,trial:item.trial,state,first,second,adjudication:a,source_pinned:sourcePinned,proposal_consensus:consensus,analysis_status:"HOLD",reasons:[...(!consensus?["No affirmative reviewer consensus"]:[]),...(!sourcePinned?["Original source hash absent"]:[]),"Separate screening, estimand, search, provenance and investigator release gates not implemented here"]});
  }
  const counts={};for(const r of rows)counts[r.state]=(counts[r.state]||0)+1;
  return {schema:"psx-malaria-reconciliation-v0.1",ledger_blob:ledgerBlob,protocol:ledger.protocol,reviewer_identity:"self-entered; distinct names do not authenticate humans or prove independence",reviewer_names:Object.fromEntries(names),history:[...history.values()].sort((a,b)=>a.timestamp.localeCompare(b.timestamp)||a.role.localeCompare(b.role)||a.item_id.localeCompare(b.item_id)),counts,rows,adjudication_tasks:tasks,release_allowed:false,allmeta_export_allowed:false};
}
