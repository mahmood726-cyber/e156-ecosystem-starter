// Node replay: node replay-practecal-ema-rob2-v0.1.mjs
import fs from 'node:fs';
function validate(p,o){
 if(p.authorization===true||p.context.authorization!==false||p.status!=="AI evidence staging only")return false;
 if(p.resultId!=="PRACTECAL|unfavorable|72w|assignment"||p.cards.length!==5)return false;
 const ids=new Set();
 for(const c of p.cards){
 if(ids.has(c.id)||!["D1","D2","D3","D4","D5"].includes(c.domain)||c.id!==p.resultId+"|"+c.domain||!o.cards.some(x=>x.id===c.id)||!c.location||!c.evidence||!c.question||!c.sourceIds.length||c.sourceIds.some(s=>!p.sources[s])||c.signallingResponses!==null||c.proposedJudgment!==null||c.adjudication!==null||!Array.isArray(c.humanJudgments)||c.humanJudgments.length!==0)return false;ids.add(c.id);
 }return true;
}
function selfTest(p,o){
 const checks=[]; const check=(name,ok)=>checks.push({name,pass:!!ok});const mutate=(name,fn)=>{const q=JSON.parse(JSON.stringify(p));fn(q);check(name,!validate(q,o))};
 check("valid addendum",validate(p,o));check("prior 30 cards preserved",o.cards.length===30);check("five target IDs",p.cards.every(c=>o.cards.some(x=>x.id===c.id)));check("no safety result mutation",p.cards.every(c=>!c.id.includes("received")));
 mutate("duplicate domain",q=>q.cards[1]=q.cards[0]);mutate("missing domain",q=>q.cards.pop());mutate("wrong result",q=>q.resultId="PRACTECAL|safety");mutate("wrong card ID",q=>q.cards[0].id="x");mutate("unknown source",q=>q.cards[0].sourceIds=["x"]);mutate("missing locator",q=>q.cards[0].location="");mutate("invented human judgement",q=>q.cards[0].humanJudgments=[{name:"Synthetic"}]);mutate("premature proposed judgement",q=>q.cards[0].proposedJudgment="Low");mutate("premature signalling",q=>q.cards[0].signallingResponses={a:"Y"});mutate("premature adjudication",q=>q.cards[0].adjudication="resolved");mutate("authorization",q=>q.context.authorization=true);
 return checks;
}
const p=JSON.parse(fs.readFileSync(new URL('./practecal-ema-rob2-addendum-v0.1.json',import.meta.url),'utf8'));
const o=JSON.parse(fs.readFileSync(new URL('./result-evidence-v0.3.json',import.meta.url),'utf8'));
const checks=selfTest(p,o); console.log(JSON.stringify(checks,null,2));if(checks.some(c=>!c.pass))process.exitCode=1;
