// Generic discovery helper; no real papers or contact data. Not a clearance engine.
export function classifyRecords(records, start, end) {
  const doiKey = v => String(v??"").trim().toLowerCase().replace(/^https?:\/\/(?:dx\.)?doi\.org\//,"").replace(/^doi:\s*/,"");
  const dateOK = v => typeof v==="string" && /^\d{4}-\d{2}-\d{2}$/.test(v) && !isNaN(Date.parse(v)) && new Date(v).toISOString().slice(0,10)===v;
  if(!dateOK(start)||!dateOK(end)||start>end) throw Error("invalid discovery interval");
  const groups=[];
  for(const record of records){
    const doi=doiKey(record.doi),pmid=String(record.pmid??"").trim();
    const d= /^10\.\d{4,9}\/\S+$/.test(doi)?doi:"", p=/^\d+$/.test(pmid)?pmid:"";
    const matches=groups.filter(g=>(d&&g.dois.includes(d))||(p&&g.pmids.includes(p)));
    const g={dois:[...new Set([d,...matches.flatMap(x=>x.dois)].filter(Boolean))],pmids:[...new Set([p,...matches.flatMap(x=>x.pmids)].filter(Boolean))],records:[...matches.flatMap(x=>x.records),record]};
    for(const m of matches) groups.splice(groups.indexOf(m),1);
    groups.push(g);
  }
  return groups.map(g=>{
    const dates=[...new Set(g.records.map(r=>r.onlineDate).filter(dateOK))];
    const hold=g.dois.length>1||g.pmids.length>1||(!g.dois.length&&!g.pmids.length)||dates.length!==1;
    return {...g,dates,status:hold?"identity_or_date_hold":dates[0]<start||dates[0]>end?"outside_online_window":"discovery_only",clearance:false};
  });
}
