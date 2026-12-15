from pathlib import Path
s=Path('../Vericiguat_Reconstruction_02.html').read_text()
def swap(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
swap('<html lang="en">','<html lang="en" data-presentation="source-trace-1">')
swap('</style>','''
/* Source trace. The fixed comparison stays separate from the editable scenarios. */
.trace{margin:18px 0 14px;border-top:2px solid #164e49;padding-top:10px}
.trace figcaption{display:flex;align-items:baseline;justify-content:space-between;gap:6px;flex-wrap:wrap;margin-bottom:10px}
.traceLine{display:grid;grid-template-columns:minmax(0,1.25fr) auto minmax(16px,.6fr) 4.5em;gap:14px;align-items:center;padding:6px 0}
.traceLine+ .traceLine{border-top:1px solid #dddcd4}
.traceLine b{font:700 30px/1.15 Georgia,serif;text-align:right}
.traceLine mark{font-weight:650}
.traceLine .wire{position:relative}
.traceLine .wire:after{content:"";position:absolute;right:0;top:-3px;border:solid #966f00;border-width:2px 2px 0 0;width:7px;height:7px;transform:rotate(45deg)}
.trace p{max-width:none;margin:8px 0 12px}
nav a{display:inline-flex;align-items:center;min-height:44px}
#source .link input{min-height:44px}
#source article{border-top:1px solid #96a8a5;min-width:0}
#fields{margin:18px 0 4px}
#fields .link:focus-within{background:#fff4c3}
#fields .link:focus-within .wire{background:#886400}
#fields input[aria-invalid=true]{border:2px solid #963116}
#fields input[data-changed=true]{background:#ffe6ce}
#source .reading{background:#edf3ef;border-left:4px solid #13615a;padding:12px 16px;margin:14px 0}
.reading #flag{margin:2px 0}
#source .reading .note{max-width:none}
#source .reading #result{font-variant-numeric:tabular-nums}
#source .reading:has([data-state=edited]){background:#fff1da;border-color:#9c5703}
#source .reading:has([data-state=invalid]){background:#fff0e9;border-color:#963116}
@media(max-width:600px){
.traceLine{grid-template-columns:auto minmax(18px,1fr) auto;gap:5px 12px;padding:9px 0}
.traceLine span:first-child{grid-column:1/-1;font-weight:650}
.traceLine b{font-size:26px}
.traceLine mark{font-size:16px}
#source .link{display:grid;grid-template-columns:auto minmax(15px,1fr) 78px auto;gap:4px 8px}
#source .link .arm{grid-column:1/-1;font-weight:650}
#source .link input{width:100%;min-width:0}
#source #result{font-size:clamp(18px,5.8vw,27px);letter-spacing:0}
#source select{width:100%}
nav{display:grid;grid-template-columns:1fr 1fr;gap:2px 10px}
nav a{border-bottom:1px solid #d6dad6}
}
@media(max-width:360px){#source .link{gap:4px}#source .reading{padding:10px}.traceLine{gap:5px 8px}}
@media(forced-colors:active){.wire{border-top:2px solid CanvasText}mark{outline:1px solid CanvasText}}
</style>''')
swap(s[s.index('<p class="lead">'):s.index('<nav>')],'''<p class="lead">How does vericiguat compare with placebo when we count every cardiovascular death, including those after a heart failure admission?</p>
<figure class="trace num" aria-labelledby="traceCaption">
<figcaption id="traceCaption"><strong>Cardiovascular deaths across both phase 3 trials</strong><a href="https://pure.rug.nl/ws/files/1491313017/1-s2.0-S0140673625016824-main.pdf#page=8">Table 2 · PDF p. 8</a></figcaption>
<div class="note">Source transcription · vericiguat + placebo → total deaths</div>
<div class="traceLine"><span>Death as the first event</span><mark>407 + 447</mark><span class="wire" aria-hidden="true"></span><b>854</b></div>
<div class="traceLine"><span>All cardiovascular deaths</span><mark>706 + 787</mark><span class="wire" aria-hidden="true"></span><b>1,493</b></div>
<p class="note">Both rows describe the same 11,155 people. The totals show how the definition changes the count. To compare treatments, <a href="#compare">see the estimates and their uncertainty</a>.</p>
</figure>
''')
swap('0.897 (0.810–0.994)','0.897 (0.809–0.994)')
swap('Pick an outcome. The final three options add the smaller trial. The yellow values are source transcriptions. Change the linked boxes to test an alternative. The original counts remain visible.','Each yellow count comes from the linked source. Edit the box at the other end of the line to try a different count. Only the calculation below changes.')
swap('<select id="choice"', '<label for="choice"><b>Outcome and trials</b></label><br><select id="choice"')
swap('<div id="result" aria-live="polite"></div><div id="flag" class="note"></div>','''<div class="reading" role="status" aria-atomic="true"><small>Risk ratio · 95% confidence interval</small><div id="result"></div><div id="flag" class="note"></div></div>
<p class="note">A risk ratio of 1 means equal observed risks. The interval depends on the pooling method. <a href="#depth">Compare methods using original counts</a> or <a href="#review">record a source check</a>. Editing a count does not verify it.</p>''')
swap("function render(){$('fields')", """const trialLabels=['VICTORIA','VICTOR','SOCRATES-REDUCED']
function render(){$('fields')""")
swap("""'<label class="link">'+t+' <mark>'+e+'</mark><span class="wire"></span><input type="number" value="'+e+'" min="1" max="'+(N-1)+'"> / '+N+'</label>'""","""'<label class="link"><span class="arm">'+t+'</span><mark>'+e+'</mark><span class="wire" aria-hidden="true"></span><input type="number" inputmode="numeric" aria-label="'+t+' events, '+trialLabels[i]+', '+keys[+$('choice').value]+', source '+e+' of '+N+'" value="'+e+'" min="1" max="'+(N-1)+'"><span>/ '+N+'</span></label>'""")
swap("$('flag').textContent=!ok?", """$('flag').dataset.state=!ok?'invalid':same?'source':'edited';
document.querySelectorAll('#fields input').forEach((input,i)=>{
 const row=D[+$('choice').value][Math.floor(i/2)],offset=2*(i%2)
 input.dataset.changed=String(vals[i]!==row[offset])
 input.setAttribute('aria-invalid',String(!Number.isInteger(vals[i])||vals[i]<=0||vals[i]>=row[offset+1]))
});
$('flag').textContent=!ok?""")
swap('Matches source transcription · 95% interval','Source counts · independent human review pending')
swap('Edited scenario · source values unchanged','Edited scenario · source counts and other analyses unchanged')
swap('These boxes track your own work locally. Nothing is submitted. Export decisions before closing. Changing analytical inputs clears the checks.', 'The review.json file contains these four checks and the current scenario. For individual screening and extraction decisions, use “Export my decisions” in the <a href="#review">personal review queue</a>. Save both before closing. Changing analytical inputs clears these four checks.')
Path('index.html').write_text(s)
Path('full.js').write_text(s.split('<script>')[1].split('</script>')[0])
