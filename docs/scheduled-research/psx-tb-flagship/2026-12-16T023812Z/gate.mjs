// PSX-TB-01; staging only, not clinical authorization. C13/D18.
export function parseToken(raw,format,kind="decimal"){
 const bad=reason=>({raw,format,kind,status:"hold",value:null,reason});
 if(typeof raw!=="string"||!["decimal","count"].includes(kind)||!["plain","en-US","de-DE"].includes(format))return bad("explicit format and token required");
 if(raw.length>100)return bad("token too long");
 const s=raw.replace(/^−/,"-");
 const pattern=format==="plain"?/^[+-]?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?$/:format==="en-US"?/^[+-]?(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?$/:/^[+-]?(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,[0-9]+)?(?:[eE][+-]?[0-9]+)?$/;
 if(!pattern.test(s))return bad("malformed or ambiguous under declared format");
 const normalized=format==="en-US"?s.replace(/,/g,""):format==="de-DE"?s.replace(/\./g,"").replace(",","."):s;
 const value=Number(normalized);
 if(!Number.isFinite(value))return bad("nonfinite");
 if(value===0&&/[1-9]/.test(normalized.split(/[eE]/)[0]))return bad("underflow");
 if(kind==="count"&&(!/^[0-9]+$/.test(normalized)||!Number.isSafeInteger(value)||value<0))return bad("count requires nonnegative exact integer token");
 return {raw,format,kind,status:"parsed",value};
}
export function routeRows(rows){
 if(!Array.isArray(rows))throw Error("array required");
 const keys=new Map();for(const r of rows){if(r&&typeof r.key==="string")keys.set(r.key,(keys.get(r.key)||0)+1)}
 return rows.map((r,index)=>{
 const reasons=[];const key=r?.key??null;
 if(typeof key!=="string"||!key.trim()||keys.get(key)!==1)reasons.push("missing/duplicate result key");
 if(!r||typeof r!=="object"||Array.isArray(r))return {index,key,source:r??null,arithmeticEligible:false,clinicalEligible:false,release:false,reasons:["invalid row"]};
 const parsed={};for(const field of ["e","n","c","m"])parsed[field]=parseToken(r[field]?.raw,r[field]?.format,"count");
 if(Object.values(parsed).some(p=>p.status!=="parsed"))reasons.push("invalid count token");
 else if(parsed.n.value<=0||parsed.m.value<=0||parsed.e.value>parsed.n.value||parsed.c.value>parsed.m.value)reasons.push("invalid four cells");
 const arithmeticEligible=reasons.length===0;
 if(r.stratum!=="A")reasons.push("not primary stratum A");
 if(r.estimand!=="assignment")reasons.push("estimand unresolved or different");
 if(r.sourceStatus!=="verified")reasons.push("source verification pending");
 if(r.conflict!==false)reasons.push("source conflict unresolved");
 if(r.exchangeability!==true)reasons.push("exchangeability unresolved");
 // Deliberately no trust in caller-provided verification/release flags. Integration not implemented.
 reasons.push("independent human/adjudication manifest not integrated; clinical hold");
 return {index,key,source:r,parsed,arithmeticEligible,clinicalEligible:false,release:false,reasons};
 });
}
