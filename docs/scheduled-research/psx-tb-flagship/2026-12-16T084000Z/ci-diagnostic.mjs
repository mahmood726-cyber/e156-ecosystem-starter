// PSX-TB-01: diagnostic only, never analysis-ready. Fixed normal quantiles from scipy.stats.norm.ppf.
const quantiles = new Map([[95,1.959963984540054],[96.6,2.1200716897421508]]);
export function diagnose(x) {
 const hold = reason => ({status:"HOLD",reason,clinicalTransfer:false});
 if (!x || typeof x!=="object") return hold("missing record");
 const {estimate,lower,upper,level,scale,method,sides,roundingTolerance}=x;
 if (![estimate,lower,upper,level,roundingTolerance].every(Number.isFinite) || roundingTolerance<0 || roundingTolerance>0.1) return hold("invalid numeric fields");
 if (sides!==2 || method!=="normal-wald-confirmed" || !quantiles.has(level)) return hold("unsupported or unconfirmed interval method/level");
 if (!["linear","log-ratio"].includes(scale)) return hold("unsupported scale");
 if (!(lower<estimate && estimate<upper)) return hold("unordered interval");
 if (scale==="log-ratio" && lower<=0) return hold("nonpositive ratio");
 const [e,l,u]=scale==="log-ratio"?[estimate,lower,upper].map(Math.log):[estimate,lower,upper];
 if (Math.abs((u+l)/2-e)>roundingTolerance+1e-12) return hold("asymmetric on estimation scale");
 const z=quantiles.get(level), half=(u-l)/2, se=half/z, wrong=half/quantiles.get(95);
 if (!Number.isFinite(se)||se<=0) return hold("invalid SE");
 return {status:"diagnostic-only",level,scale,z,se,ifMisreadAs95:wrong,seInflationPercent:100*(wrong/se-1),relativeInverseVarianceWeight:(se/wrong)**2,clinicalTransfer:false};
}
