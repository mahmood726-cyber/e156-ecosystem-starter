import {readFileSync} from 'node:fs';
const html=readFileSync(new URL('./responsive-matrix.html',import.meta.url),'utf8');
const checks={
  doctype:/<!doctype html>/i.test(html),
  viewport:/name="viewport"/.test(html),
  widths:[360,390,768].every(w=>html.includes(`width="${w}"`)&&html.includes(`result-${w}`)),
  sameOrigin:[360,390,768].every(w=>html.includes(`../../?responsive-audit=20261216T050340Z-${w}`)),
  overflowCheck:html.includes('root.scrollWidth<=viewport+1'),
  touchCheck:html.includes('x.r.width<44||x.r.height<44'),
  landmarks:['.hero h1','.statusRail','#source','#review','#downloads'].every(x=>html.includes(`'${x}'`)),
  sourceLinks:html.includes("d.querySelectorAll('#source a[href]')"),
  outputCheck:html.includes("output.startsWith('RR ')"),
  humanHold:html.includes('Human visual, keyboard and scientific review remain separate.')
};
const failed=Object.entries(checks).filter(([,ok])=>!ok).map(([name])=>name);
console.log(JSON.stringify({checks,passed:Object.keys(checks).length-failed.length,failed},null,2));
if(failed.length) process.exitCode=1;
