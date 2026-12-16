// PSX generic endpoint compatibility guard. Research preview; never authorizes release.
function componentGate(row,target){
 const reasons=[];
 if(!row || !Array.isArray(row.components) || row.components.length===0) return {compatible:false,reasons:["endpoint definition unknown"],releaseAllowed:false};
 if(!Array.isArray(target)||target.length===0) return {compatible:false,reasons:["target definition unknown"],releaseAllowed:false};
 const key=a=>[...new Set(a)].sort().join("|");
 if(key(row.components)!==key(target)) reasons.push("endpoint components differ");
 if(row.countUnit!=="participants") reasons.push("participant event counts unverified");
 if(row.estimand!=="assignment") reasons.push("assignment estimand unverified or incompatible");
 if(row.censoringOnRecurrence!==false) reasons.push("recurrence censoring present or unknown");
 if(row.denominatorVerified!==true) reasons.push("denominator unverified");
 if(row.sourceVersionVerified!==true) reasons.push("source version unverified");
 if(!Number.isSafeInteger(row.events)||!Number.isSafeInteger(row.n)||row.n<=0||row.events<0||row.events>row.n) reasons.push("invalid or missing counts");
 return {compatible:reasons.length===0,reasons,releaseAllowed:false};
}
const target=["ischemic stroke","systemic embolism"];
const good={components:target,countUnit:"participants",estimand:"assignment",censoringOnRecurrence:false,denominatorVerified:true,sourceVersionVerified:true,events:2,n:100};
const tests=[
["exact synthetic match",good,true],
["reordered components",{...good,components:[...target].reverse()},true],
["stroke plus bleeding composite",{...good,components:["ischemic stroke","hemorrhagic stroke","cryptogenic stroke","major bleeding"]},false],
["MRI substitution",{...good,components:["covert MRI lesion"]},false],
["clinical stroke alone",{...good,components:["ischemic stroke"]},false],
["event count not people",{...good,countUnit:"events"},false],
["recurrence censoring",{...good,censoringOnRecurrence:true},false],
["unknown recurrence censoring",{...good,censoringOnRecurrence:null},false],
["as-treated",{...good,estimand:"as treated"},false],
["unverified source version",{...good,sourceVersionVerified:false},false],
["missing result",{...good,events:null},false],
["unverified denominator",{...good,denominatorVerified:false},false],
["count exceeds denominator",{...good,events:101},false],
["valid zero count",{...good,events:0},true],
["missing denominator",{...good,n:null},false],
["unknown components",{...good,components:[]},false]
];
const results=tests.map(([name,row,expected])=>{const got=componentGate(row,target);return {name,expected,actual:got.compatible,reasons:got.reasons,pass:got.compatible===expected&&got.releaseAllowed===false}});
if(typeof module!=="undefined")module.exports={componentGate,results};
