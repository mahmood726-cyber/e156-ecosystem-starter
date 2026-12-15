import {mkdir,writeFile} from "node:fs/promises";
import {resolve,join} from "node:path";
import {createHash} from "node:crypto";
const pubQuery="((\"Tuberculosis\"[Mesh] OR tuberculo*[tiab]) AND (\"Tuberculosis, Multidrug-Resistant\"[Mesh] OR rifampicin-resistan*[tiab] OR rifampin-resistan*[tiab] OR multidrug-resistan*[tiab] OR drug-resistan*[tiab] OR MDR-TB[tiab] OR RR-TB[tiab] OR pre-XDR[tiab] OR XDR-TB[tiab]) AND (randomized controlled trial[pt] OR controlled clinical trial[pt] OR random*[tiab] OR trial[tiab] OR noninferior*[tiab] OR non-inferior*[tiab] OR allocat*[tiab]))";
const regTerm="(rifampicin OR rifampin OR multidrug OR MDR OR RR-TB OR XDR OR drug-resistant)";
function check(ok,msg){if(!ok)throw new Error(msg)}

function count(v){check((typeof v==="number"||typeof v==="string")&&/^\d+$/.test(String(v))&&Number.isSafeInteger(Number(v)),"invalid count");return Number(v)}

function unique(ids,pattern){check(Array.isArray(ids)&&ids.every(x=>typeof x==="string"&&pattern.test(x)),"invalid identifiers");check(new Set(ids).size===ids.length,"duplicate identifiers");return ids}

async function collectPubMed(read,query){
 const root="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/";
 const data=await read("pubmed-esearch.json",root+"esearch.fcgi?db=pubmed&retmode=json&retmax=9999&term="+encodeURIComponent(query));
 const s=JSON.parse(data).esearchresult;check(s&&!s.errorlist&&!s.ERROR,"ESearch error or translation failure");
 const n=count(s.count);check(n<=9999,"PubMed result limit; require documented partition before retrieval");
 check(typeof s.querytranslation==="string"&&s.querytranslation.length>0,"missing translated query");
 const ids=unique(s.idlist,/^\d+$/);check(ids.length===n,"ESearch count mismatch");
 for(let i=0;i<ids.length;i+=100){
  const batch=ids.slice(i,i+100);
  const xml=await read("pubmed-efetch-"+String(i).padStart(6,"0")+".xml",root+"efetch.fcgi?db=pubmed&retmode=xml&id="+batch.join(","));
  check(/<PubmedArticleSet[\s>]/.test(xml)&&/<\/PubmedArticleSet>/.test(xml)&&!/<ERROR[\s>]/i.test(xml),"incomplete or error EFetch XML");
  // Only the article's primary identifier, not referenced PMIDs. Book records separately supported.
  const got=[...xml.matchAll(/<(?:MedlineCitation|BookDocument)(?:\s[^>]*)?>\s*<PMID(?:\s[^>]*)?>(\d+)<\/PMID>/g)].map(x=>x[1]);
  unique(got,/^\d+$/);check(got.length===batch.length&&batch.every(x=>got.includes(x)),"EFetch identifiers mismatch");
 }
 return {status:"retrieved_pending_librarian_review",count:n,ids,queryTranslation:s.querytranslation,warnings:s.warninglist??null};
}

async function collectRegistry(read,term){
 const root="https://clinicaltrials.gov/api/v2/studies?query.cond=Tuberculosis&query.term="+encodeURIComponent(term)+"&pageSize=100&countTotal=true";
 const ids=[],tokens=new Set();let token=null,n=null,page=0;
 do{
  const data=JSON.parse(await read("ctgov-"+String(page++).padStart(5,"0")+".json",root+(token?"&pageToken="+encodeURIComponent(token):"")));
  check(Array.isArray(data.studies),"registry studies missing");
  if(n===null)n=count(data.totalCount);else if(data.totalCount!==undefined)check(count(data.totalCount)===n,"registry total changed");
  for(const s of data.studies)ids.push(s?.protocolSection?.identificationModule?.nctId);
  unique(ids,/^NCT\d{8}$/);check(ids.length<=n,"registry count exceeded");
  token=data.nextPageToken??null;
  if(token!==null){check(typeof token==="string"&&token.length>0&&!tokens.has(token)&&data.studies.length>0,"invalid/repeated registry page token");tokens.add(token)}
 }while(token!==null);
 check(ids.length===n,"registry count mismatch");
 return {status:"retrieved_pending_librarian_review",count:n,ids};
}

async function selftest(){
 let total=0;
 const eq=(a,b)=>check(JSON.stringify(a)===JSON.stringify(b),"unexpected test result");
 const pub=(n,ids)=>JSON.stringify({esearchresult:{count:String(n),idlist:ids,querytranslation:"test translation"}});
 const xml=ids=>"<PubmedArticleSet>"+ids.map(x=>'<PubmedArticle><MedlineCitation><PMID Version="1">'+x+"</PMID></MedlineCitation></PubmedArticle>").join("")+"</PubmedArticleSet>";
 const study=id=>({protocolSection:{identificationModule:{nctId:id}}});
 async function reject(fn,word){let e;try{await fn()}catch(x){e=x}check(e&&String(e).includes(word),"expected rejection: "+word);total++}
 const p=await collectPubMed(async name=>name.includes("esearch")?pub(2,["1","2"]):xml(["2","1"]),"test");
 eq(p.ids,["1","2"]);total++;
 await reject(()=>collectPubMed(async()=>pub(10000,[]),"test"),"result limit");
 await reject(()=>collectPubMed(async()=>pub(2,["1"]),"test"),"count mismatch");
 await reject(()=>collectPubMed(async name=>name.includes("esearch")?pub(2,["1","2"]):xml(["1","3"]),"test"),"identifiers mismatch");
 await reject(()=>collectPubMed(async()=>pub(2,["1","1"]),"test"),"duplicate");
 const r=await collectRegistry(async name=>JSON.stringify(name.includes("00000")?{totalCount:2,studies:[study("NCT00000001")],nextPageToken:"next"}:{studies:[study("NCT00000002")]}),"test");
 eq(r.ids,["NCT00000001","NCT00000002"]);total++;
 await reject(()=>collectRegistry(async()=>JSON.stringify({totalCount:2,studies:[study("NCT00000001")]}),"test"),"count mismatch");
 await reject(()=>collectRegistry(async()=>JSON.stringify({totalCount:2,studies:[study("NCT00000001")],nextPageToken:"next"}),"test"),"duplicate");
 let i=0;await reject(()=>collectRegistry(async()=>JSON.stringify({totalCount:3,studies:[study("NCT0000000"+(++i))],nextPageToken:"next"}),"test"),"repeated registry page token");
 eq((await collectRegistry(async()=>JSON.stringify({totalCount:0,studies:[]}),"test")).count,0);total++;
 return total;
}
async function main(){
 if(process.argv[2]==="--selftest"){console.log("Synthetic tests passed:",await selftest());return}
 if(!process.argv[2])throw new Error("Usage: node retrieve-primary.mjs NEW_OUTPUT_DIRECTORY");
 const out=resolve(process.argv[2]);await mkdir(out); // refuse overwrite, including prior failed run
 const manifest={protocolCommit:"025b533c87a73e49be40d7bd788bcbe12abfc77e",startedAt:new Date().toISOString(),scope:"primary concept queries only; NOT full protocol search",queries:{pubmed:pubQuery,ctgovCondition:"Tuberculosis",ctgovTerm:regTerm},requests:[],sources:{}};
 const sha=bytes=>createHash("sha256").update(bytes).digest("hex");
 const save=()=>writeFile(join(out,"manifest.json"),JSON.stringify(manifest,null,2)+"\n");
 let serial=0;
 const read=async(name,url)=>{
  let last;
  for(let attempt=1;attempt<=3;attempt++){
   await new Promise(r=>setTimeout(r,attempt===1?400:attempt*1000));
   const entry={url,attempt,startedAt:new Date().toISOString(),file:null};manifest.requests.push(entry);
   try{
    const response=await fetch(url,{signal:AbortSignal.timeout(45000),headers:{"Accept":"application/json, application/xml, text/xml"}});
    const bytes=Buffer.from(await response.arrayBuffer());
    const filename=String(++serial).padStart(5,"0")+"-"+name;
    await writeFile(join(out,filename),bytes,{flag:"wx"});
    Object.assign(entry,{httpStatus:response.status,file:filename,sha256:sha(bytes),byteLength:bytes.length});
    if(!response.ok)throw new Error("HTTP "+response.status);
    entry.finishedAt=new Date().toISOString();await save();return bytes.toString("utf8");
   }catch(e){last=e;entry.error=String(e);entry.finishedAt=new Date().toISOString();await save()}
  }
  throw last;
 };
 await save();
 for(const [key,fn] of [["pubmed",()=>collectPubMed(read,pubQuery)],["clinicaltrials",()=>collectRegistry(read,regTerm)]]){
  try{manifest.sources[key]=await fn()}catch(e){manifest.sources[key]={status:"incomplete",count:null,ids:null,error:String(e)}}
  await save();
 }
 manifest.finishedAt=new Date().toISOString();await save();
 if(Object.values(manifest.sources).some(x=>x.status==="incomplete"))process.exitCode=2;
}
main().catch(e=>{console.error(e);process.exitCode=1});
