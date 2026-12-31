"""Generate a self-contained interval explorer; no remote scripts or services."""
import json
from pathlib import Path
from analysis import load,stats
root=Path(__file__).resolve().parent
samples,ranges=load()
payload=json.dumps({'samples':samples,'ranges':ranges,'audit':stats(samples,ranges)},ensure_ascii=False)
template="""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Time within earth mortar | AlUla Old Town</title>
<style>
:root{--paper:#f7f1e5;--ink:#243638;--muted:#5b7070;--char:#9b573c;--fiber:#278580;--line:#d7cebc}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 system-ui,sans-serif}
header{background:#243b3b;color:#f7f1e5;padding:2.5rem max(1.25rem,calc((100vw - 1100px)/2));border-bottom:6px solid #d6a66c}header p{max-width:850px;color:#c9d7d2}
.eyebrow{font-size:.82rem;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#e8c993}
h1{font:700 clamp(2.25rem,5vw,3.8rem)/1.04 Georgia,serif;max-width:900px;margin:.5rem 0 1rem}
main{max-width:1150px;padding:1.5rem;margin:auto}h2{font:700 1.8rem/1.2 Georgia,serif;margin:1.8rem 0 .7rem}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(138px,1fr));gap:.8rem}.card,.panel{border:1px solid var(--line);background:#fbf8ef;padding:1rem;border-radius:8px}.card strong{font-size:2rem;font-family:Georgia,serif;display:block}.card small{color:var(--muted)}
.filters{display:flex;flex-wrap:wrap;gap:.9rem;align-items:end}.filters label{display:grid;gap:.3rem;font-weight:650}select{font:inherit;color:var(--ink);border:1px solid #8d9c91;border-radius:6px;padding:.55rem;background:white;min-width:145px}
.legend{display:flex;flex-wrap:wrap;gap:1rem;font-size:.9rem;margin:1rem 0}.sw{display:inline-block;width:24px;height:7px;vertical-align:middle;margin-right:6px}.legend span{display:inline-flex;align-items:center}
.chart{overflow:auto;border:1px solid var(--line);border-radius:7px;background:white}.chart svg{min-width:720px;width:100%;display:block}.meta{font-size:.88rem;color:var(--muted)}
#detail{margin-top:1rem;border-left:4px solid #c29462;padding:1rem;background:#f1e8d6}#detail h3{margin:.1rem 0 .4rem}
table{width:100%;border-collapse:collapse;font-size:.94rem}th,td{text-align:left;border-bottom:1px solid var(--line);padding:.6rem;vertical-align:top}th{color:var(--muted);font-size:.82rem;text-transform:uppercase;letter-spacing:.035em}
tr[tabindex]{cursor:pointer}tr[tabindex]:hover,tr[tabindex]:focus{outline:2px solid #b48755;background:#f1e4cf}
.tablewrap{overflow:auto}.note{border-left:4px solid #2c8581;padding:.8rem 1rem;background:#e3efeb}
a{color:#1a6663;text-decoration-thickness:.08em;text-underline-offset:3px}button{font:inherit;padding:.5rem .8rem;border:1px solid #b7b5a8;border-radius:5px;background:white;color:var(--ink);cursor:pointer}
@media(max-width:600px){main{padding:1rem}.panel{padding:.75rem}header{padding:1.7rem 1rem}}
</style></head><body>
<header><div class="eyebrow">Independent archaeological data study · Fallon Akerson</div>
<h1>Time within earth mortar</h1><p>AlUla Old Town, Saudi Arabia. Explore the published radiocarbon intervals of organic material extracted from earth mortars and an excavated soil layer, and see why material and context matter.</p></header>
<main><div class="cards"><div class="card"><strong>11</strong><small>organic samples</small></div><div class="card"><strong>6</strong><small>building units</small></div><div class="card"><strong>33</strong><small>listed calibrated intervals</small></div><div class="card"><strong>2 + 1</strong><small>nonoverlapping + matching pairs</small></div></div>
<p class="note"><strong>Read carefully:</strong> the lines are published 2σ intervals, not a continuous probability curve. Arrowheads mean the source gives no final endpoint after 1950. These ranges date organic matter, not a demonstrated wall-construction event.</p>
<section class="panel"><h2>Explore the dated samples</h2>
<div class="filters"><label>Zone<select id="zone"><option value="">Both zones</option><option>north</option><option>south</option></select></label>
<label>Material<select id="material"><option value="">All materials</option><option>charcoal</option><option>vegetable fiber</option></select></label>
<label>Context<select id="context"><option value="">All contexts</option><option>standing wall</option><option>underground wall</option><option>soil from archaeological excavation</option></select></label>
<button id="reset" type="button">Reset filters</button></div>
<div class="legend"><span><i class="sw" style="background:#9b573c"></i>Charcoal</span><span><i class="sw" style="background:#278580"></i>Vegetable fiber</span><span>→ open-ended post-1950</span></div>
<p id="count" class="meta" aria-live="polite"></p>
<div id="chart" class="chart" aria-label="Calibrated date interval chart"></div>
<div id="detail" aria-live="polite"></div>
<div class="tablewrap"><table><thead><tr><th>Sample</th><th>Unit/zone</th><th>Material and context</th><th>Conventional age</th><th>Published intervals (CE and %)</th></tr></thead><tbody id="rows"></tbody></table></div></section>
<h2>Why the paired samples matter</h2>
<div class="cards"><div class="card"><strong>U54</strong><p>Same northern standing-wall context: no overlap between listed charcoal and fiber intervals.</p></div><div class="card"><strong>U74</strong><p>Same northern standing-wall context: no overlap in listed intervals.</p></div><div class="card"><strong>U687</strong><p>Separate excavated southern walls: charcoal and fiber have identical published intervals.</p></div></div>
<p>The contrast is consistent with the need for building stratigraphy and careful selection of short-lived material, rather than taking an organic inclusion as a direct building date. Overlap does not prove contemporaneity. Sampling is small and purposive; there is no town-wide phase estimate.</p>
<h2>Provenance</h2><p>Adapted from Gilento et al. (2024), <em>Radiocarbon</em> 66(3), 464–484, Table 3: <a href="https://doi.org/10.1017/RDC.2024.59">DOI 10.1017/RDC.2024.59</a> (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>). Zone/context labels derive from the article’s descriptions; no coordinates or imagery are included. The table's material count (8 charcoal, 3 fiber) conflicts with the methods narrative (7, 4); the table is preserved. A U386 BP age assignment inconsistency in the running text is not resolved here.</p><p>AI-assisted independent portfolio exercise, informed by archaeological monitoring experience. Not a prior employer deliverable, sample collection, architectural survey, restoration project or original research attributed to Fallon.</p></main>
<script id="dataset" type="application/json">__DATA__</script>
<script>
const data=JSON.parse(document.getElementById('dataset').textContent);
const order=[54,74,386,670,687,408], col={'charcoal':'#9b573c','vegetable fiber':'#278580'};
const $=id=>document.getElementById(id);
const esc=x=>String(x).replace(/[&<>"]/g,k=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[k]));
const matches=(s,q)=>Object.keys(q).every(k=>!q[k]||s[k]===q[k]);
const intervals=s=>data.ranges.filter(r=>r.sample===s.sample).sort((a,b)=>a.start_ce-b.start_ce);
const phrase=r=>r.start_ce+'–'+r.end_label+' ('+r.published_probability_pct+'%)';
function select(id){
 const s=data.samples.find(s=>s.sample===id);
 if(!s){$('detail').innerHTML='<strong>No results.</strong> Try another filter.';return;}
 $('detail').innerHTML='<h3>'+esc(s.sample)+'</h3><div><strong>Lab:</strong> '+esc(s.lab)+' · U'+s.unit+' · '+esc(s.zone)+' · '+esc(s.context)+'</div><div><strong>Material:</strong> '+esc(s.material)+' · Conventional age '+s.ageBP+' ± '+s.errorBP+' BP · δ¹³C '+s.d13C_permil+'‰</div><p><strong>Published ranges:</strong> '+intervals(s).map(r=>esc(phrase(r))).join('; ')+'</p><small>Percentages are the reported mass of each interval, not uniform probability within it.</small>';
}
function render(){
 const q={zone:$('zone').value,material:$('material').value,context:$('context').value};
 const list=data.samples.filter(s=>matches(s,q)).sort((a,b)=>order.indexOf(a.unit)-order.indexOf(b.unit)||a.sample.localeCompare(b.sample));
 $('count').textContent=list.length+' of '+data.samples.length+' samples shown';
 const w=1000,left=220,right=970,x=y=>left+(y-1430)/540*(right-left);
 const h=95+list.length*43;
 let svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+w+' '+h+'" role="img" aria-label="Calibrated intervals, calendar years CE"><defs><marker id="arrowC" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#9b573c"/></marker><marker id="arrowF" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#278580"/></marker></defs>';
 for(let year=1450;year<=1950;year+=50){svg+='<line x1="'+x(year)+'" y1="20" x2="'+x(year)+'" y2="'+(h-49)+'" stroke="#d5d2c5"/><text x="'+x(year)+'" y="'+(h-24)+'" text-anchor="middle" fill="#586665" font-size="13">'+year+'</text>'}
 list.forEach((s,i)=>{const y=35+i*43,c=col[s.material];svg+='<rect y="'+(y-18)+'" width="1000" height="37" fill="'+(i%2?'#faf7ef':'#f2eee2')+'" opacity=".6"/><text x="14" y="'+(y+4)+'" fill="#243638" font-weight="650" font-size="13">U'+s.unit+' · '+esc(s.sample.split('_').pop())+' · '+esc(s.zone)+'</text>';
 intervals(s).forEach(r=>{const e=r.end_ce===null?1950:r.end_ce;svg+='<g data-sample="'+esc(s.sample)+'" tabindex="0" role="button" aria-label="'+esc(s.sample+' '+phrase(r))+'"><title>'+esc(s.sample+' · '+phrase(r))+'</title><line x1="'+x(r.start_ce)+'" y1="'+y+'" x2="'+x(e)+'" y2="'+y+'" stroke="'+c+'" stroke-width="8"/>'+(r.end_ce===null?'<line x1="'+x(1950)+'" y1="'+y+'" x2="'+x(1964)+'" y2="'+y+'" stroke="'+c+'" stroke-width="2" marker-end="url(#arrow'+(s.material==='charcoal'?'C':'F')+')"/>':'')+'</g>'});
 });
 svg+='<text x="595" y="'+(h-5)+'" text-anchor="middle" fill="#586665" font-size="13">Calibrated calendar year (CE)</text></svg>';
 $('chart').innerHTML=svg;
 $('rows').innerHTML=list.map(s=>'<tr tabindex="0" data-sample="'+esc(s.sample)+'"><td><strong>'+esc(s.sample)+'</strong><br><small>'+esc(s.lab)+'</small></td><td>U'+s.unit+'<br>'+esc(s.zone)+'</td><td>'+esc(s.material)+'<br><small>'+esc(s.context)+'</small></td><td>'+s.ageBP+' ± '+s.errorBP+' BP</td><td>'+intervals(s).map(r=>esc(phrase(r))).join('<br>')+'</td></tr>').join('');
 document.querySelectorAll('[data-sample]').forEach(el=>{el.addEventListener('click',()=>select(el.dataset.sample));el.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();select(el.dataset.sample)}})});
 select(list[0]?.sample || '');
}
['zone','material','context'].forEach(id=>$(id).addEventListener('change',render));
$('reset').addEventListener('click',()=>{['zone','material','context'].forEach(id=>$(id).value='');render()});
render();
</script></body></html>"""
(root/'index.html').write_text(template.replace('__DATA__',payload),encoding='utf-8')
