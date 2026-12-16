// ODIn-AF diagnostic only. No pooled or verified human result.
function diagnostic() {
 const off=101,on=99,restart=10,stop=2;
 const safOff=off-restart+stop,safOn=on+restart-stop;
 const observedOff=off-11,observedOn=on-13;
 return {safOff,safOn,observedOff,observedOn,saeOff:18/safOff,saeOn:34/safOn,bleedOff:1/safOff,bleedOn:2/safOn,missingFailureOff:11/off,missingFailureOn:15/on,observedMRI_RD:0/observedOff-2/observedOn,missingFailure_RD:11/off-15/on,anyAE_total:72+46};
}
function run() {
 const d=diagnostic(), close=(a,b)=>Math.abs(a-b)<1e-12;
 const checks=[["safety denominators",d.safOff===93&&d.safOn===107],["total conserved",d.safOff+d.safOn===200],["MRI denominators",d.observedOff===90&&d.observedOn===86],["SAE rounding",Math.round(d.saeOff*1000)===194&&Math.round(d.saeOn*1000)===318],["missing as failure rounding",Math.round(d.missingFailureOff*1000)===109&&Math.round(d.missingFailureOn*1000)===152],["AE total",d.anyAE_total===118],["observed RD",close(d.observedMRI_RD,-2/86)],["missing failure RD",close(d.missingFailure_RD,11/101-15/99)],["SAF bleed percent differs from displayed ITT rounding",Math.round(d.bleedOn*1000)===19&&Math.round(d.bleedOff*1000)===11]];
 return {diagnostic:d,checks:checks.map(([name,pass])=>({name,pass})),passed:checks.filter(x=>x[1]).length,total:checks.length};
}
if(typeof module!=="undefined"){module.exports={diagnostic,run};if(require.main===module)console.log(JSON.stringify(run(),null,2));}
