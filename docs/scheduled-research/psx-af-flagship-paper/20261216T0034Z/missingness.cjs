// Hypothetical binary assignments among non-assessed randomized participants. NOT a clinical risk estimate; may be undefined for death or other intercurrent events.
function missingness(nW,aW,eW,nC,aC,eC){
  const z=[nW,aW,eW,nC,aC,eC];
  if(!z.every(Number.isSafeInteger)||nW<=0||nC<=0||aW<=0||aC<=0||eW<0||eC<0||eW>aW||eC>aC||aW>nW||aC>nC)throw new Error("Invalid nested participant counts");
  const mW=nW-aW,mC=nC-aC;
  const rd=(w,c)=>(eW+w)/nW-(eC+c)/nC;
  return {missing:{withdrawal:mW,continuation:mC},observed:{withdrawal:eW/aW,continuation:eC/aC,rd:eW/aW-eC/aC},hypothetical:{min:rd(0,mC),max:rd(mW,0),neither:rd(0,0),both:rd(mW,mC)},analysis_release:false};
}
module.exports={missingness};
