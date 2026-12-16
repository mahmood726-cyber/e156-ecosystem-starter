function audit(r){
 const {experimentalEvents:a,experimentalN:n,controlEvents:c,controlN:m}=r;
 if(![a,n,c,m].every(Number.isSafeInteger)||n<=0||m<=0||a<0||c<0||a>n||c>m)throw Error("invalid participant counts");
 if(![r.rr,r.rrLower,r.rrUpper,r.rdPer1000,r.rdLower,r.rdUpper].every(Number.isFinite)||r.rr<0||r.rrLower<0||r.rrLower>r.rrUpper||r.rdLower>r.rdUpper)throw Error("invalid interval");
 const crudeRD=1000*(a/n-c/m),independentRD=1000*(a*m-c*n)/(n*m),crudeRR=c===0?null:(a/n)/(c/m);
 const correctedRR=(a+.5)/(n+1)/((c+.5)/(m+1));
 const issues=[];
 if(r.rdPer1000<r.rdLower-.5||r.rdPer1000>r.rdUpper+.5)issues.push("RD_POINT_OUTSIDE_REPORTED_INTERVAL");
 if(r.rr<r.rrLower-.005||r.rr>r.rrUpper+.005)issues.push("RR_POINT_OUTSIDE_REPORTED_INTERVAL");
 if(crudeRR!==null&&((crudeRR<1&&r.rr>1.005)||(crudeRR>1&&r.rr<.995)))issues.push("RR_DIRECTION_DISAGREES_WITH_CRUDE_COUNTS");
 return {id:r.id,crudeRD,independentRD,crudeRR,illustrativeHalfCellRR:correctedRR,issues,status:"HOLD",humanVerified:false,analysisAuthorized:false,busEnvelope:null};
}
export {audit};
