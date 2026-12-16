// Executable original diagnostic, no clinical model.
function run(){
const tests=[]; const check=(name,f)=>{try{if(!f())throw Error('assertion false');tests.push({name,pass:true})}catch(e){tests.push({name,pass:false,error:String(e)})}};
const pct=(n,d)=>{if(!Number.isInteger(n)||!Number.isInteger(d)||d<=0||n<0||n>d)throw Error('invalid counts');return 100*n/d};
const inv=(h,l,u)=>{if(!(l>0&&l<=h&&h<=u))throw Error('invalid interval');return [1/h,1/u,1/l]};
const near=(a,b)=>Math.abs(a-b)<1e-8;
check('conditional MRI',()=>near(pct(1104,1134),97.35449735449735));
check('small-lesion denominator',()=>590+568===1158);
check('population difference not overlap',()=>1158-1104===54);
check('conditional noncompletion',()=>1134-1104===30);
check('clinical count orientation',()=>near((7/643)/(5/641),1.3956454121306376));
check('HR inversion',()=>{const a=inv(2.51,.79,7.95);return near(a[0],.39840637450199207)&&near(a[1],.12578616352201258)&&near(a[2],1.2658227848101264)});
check('invalid counts',()=>{try{pct(3,2);return false}catch{return true}});
check('invalid interval',()=>{try{inv(2,3,4);return false}catch{return true}});
return tests;
}
if(typeof module!=='undefined'){module.exports=run;if(require.main===module){const t=run();console.log(JSON.stringify(t,null,2));if(t.some(x=>!x.pass))process.exitCode=1;}}
