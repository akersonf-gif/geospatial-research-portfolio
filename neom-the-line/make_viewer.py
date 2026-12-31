"""Build an offline, self-contained interactive viewer from the published JPEG outputs."""
from pathlib import Path
import json,base64
p=Path(__file__).resolve().parent
images=['data:image/jpeg;base64,'+base64.b64encode((p/'outputs'/f'{y}.jpg').read_bytes()).decode() for y in [2020,2022,2024,2026]]
html=r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>NEOM | The Line in Four Frames</title>
<style>
:root{color-scheme:dark;--bg:#142528;--panel:#24383b;--ink:#f2ead8;--gold:#f5cf83;--muted:#b9c9c6}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,sans-serif}main{max-width:1160px;margin:auto;padding:40px 24px}
small,.eyebrow{font-weight:600;letter-spacing:.13em;color:var(--gold);font-size:.75rem}h1{font:clamp(2.5rem,7vw,5rem)/.98 Georgia,serif;letter-spacing:-.045em;margin:.4em 0 .18em}h2{font-size:1.3rem;margin:0 0 .8rem}p{margin:.5rem 0;color:var(--muted)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:24px 0}.stat,.card{background:var(--panel);border:1px solid #3d5255;border-radius:16px;padding:18px}.stat strong{font-size:clamp(1.4rem,4vw,2.4rem);color:var(--gold);display:block}.stat span{font-size:.9rem}
.controls{display:flex;flex-wrap:wrap;gap:12px;align-items:end;justify-content:space-between;margin-bottom:12px}label{font-size:.85rem;color:var(--muted);display:block}select,button{font:inherit;border:1px solid #7c9390;border-radius:9px;color:var(--ink);background:#142528;padding:10px;cursor:pointer}button:hover,button[aria-pressed=true]{border-color:var(--gold);color:var(--gold)}a{color:var(--gold)}
canvas{width:100%;display:block;border:1px solid #456064;border-radius:12px;background:#0c1719}
input[type=range]{width:100%;accent-color:var(--gold);min-height:34px}input:focus-visible,select:focus-visible,button:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
.dates{display:flex;justify-content:space-between;gap:10px;font-size:.9rem;color:var(--gold);font-weight:700}#caption{font-size:.85rem;min-height:2.5em}.story{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:18px 0}.story b{color:var(--gold)}footer{font-size:.85rem;margin-top:22px;color:var(--muted)}
@media(max-width:640px){main{padding:24px 12px}.grid{grid-template-columns:1fr 1fr}.grid .stat:last-child{grid-column:1/-1}.story{grid-template-columns:1fr}.card{padding:12px}select{max-width:150px}}
</style></head><body><main>
<div class="eyebrow">FALLON AKERSON &nbsp; / &nbsp; EARTH OBSERVATION PORTFOLIO</div>
<h1>NEOM<br>The Line in Four Frames.</h1>
<p>Six years of visible landscape transformation along the western coastal segment, Tabuk Province, Saudi Arabia. Actual Sentinel-2 satellite observations, not concept renderings.</p>
<div class="grid"><div class="stat"><strong>162 km²</strong><span>Fixed study window</span></div><div class="stat"><strong>99.30%</strong><span>All-date pixel quality pass rate</span></div><div class="stat"><strong>4 scenes</strong><span>Dec 2020–Dec 2026</span></div></div>
<section class="card"><h2>Explore the chronology</h2>
<div class="controls"><label>Before / left<select id="left"><option value="0">21 Dec 2020</option><option value="1">21 Dec 2022</option><option value="2">05 Dec 2024</option><option value="3">30 Dec 2026</option></select></label><label>After / right<select id="right"><option value="0">21 Dec 2020</option><option value="1">21 Dec 2022</option><option value="2">05 Dec 2024</option><option value="3" selected>30 Dec 2026</option></select></label><label>Focus area<select id="zoom"><option value="0">Full coastal window</option><option value="1">Western cut</option><option value="2">Rectangular compounds</option></select></label><button id="labels" aria-pressed="true">Annotations on</button></div>
<div class="dates"><span id="dl">2020</span><span id="dr">2026</span></div>
<canvas id="map" width="1200" height="600" role="img" aria-label="Same geographic window of the selected satellite images, split by the comparison slider."></canvas>
<label for="swipe">Drag the comparison slider, or use the arrow keys.</label><input type="range" id="swipe" min="0" max="100" value="50">
<p id="caption" aria-live="polite"></p><p>North up · shared UTM 36N grid · 20 m display pixels from native 10 m RGB · fixed display stretch. Date-specific color differences may also reflect illumination or processing.</p>
</section>
<div class="story"><article class="card"><small>01 · WESTERN CUT</small><h2>From desert to excavation</h2><p>Prominent cut not discernible in the 2020 baseline; approximately <b>2.9 km</b> visually traceable in 2022 and <b>3.5 km</b> in both 2024 and 2026. A conservative trace of one selected feature, not total construction length.</p></article><article class="card"><small>02 · RECTANGULAR COMPOUNDS</small><h2>New geometric features</h2><p>Two clear rectangular compound envelopes visible by 2024 and still present in 2026. Approximate combined envelope: <b>~70 ha</b>. This includes open land inside the boundary, not just structures.</p></article></div>
<section class="card"><h2>What the imagery can and cannot tell us</h2><p>Roads and linear earthworks become visible, and later rectangular features can be delineated. The imagery does not establish the function of those features, excavation depth, work activity between acquisitions, completion percentages, or archaeological impacts.</p><p>Independent retrospective, AI-assisted learning study informed by Fallon's 2022 NEOM-region field experience. No employer records or archaeology-site coordinates are included.</p></section>
<footer>Contains modified Copernicus Sentinel data (2020, 2022, 2024, 2026), via <a href="https://earth-search.aws.element84.com/v1">Element 84 Earth Search</a>. <a href="https://www.neom.com/en-us/regions/theline">Public project context</a>. Full methodology and provenance are available in the GitHub case study.</footer>
</main><script>
const sources=IMAGES, dates=['21 Dec 2020','21 Dec 2022','05 Dec 2024','30 Dec 2026'];
const notes=['Pre-announcement baseline: existing tracks, shoreline and desert; later prominent cut not discernible.','Early linear ground disturbance and excavation-like cuts are visible.','Expanded visible coastal cut and two rectangular compounds.','Cut and compounds remain visible; activity or completion cannot be inferred.'];
const regions=[[0,0,900,450],[60,175,265,80],[120,292.5,125,80]];
const canvas=document.querySelector('#map'),ctx=canvas.getContext('2d'),left=document.querySelector('#left'),right=document.querySelector('#right'),zoom=document.querySelector('#zoom'),swipe=document.querySelector('#swipe'),toggle=document.querySelector('#labels');
const imgs=sources.map(s=>{let im=new Image();im.src=s;return im;});
let annotated=true;
const traces={1:[[2.02,4.62],[3.20,4.58],[4.10,4.54],[4.88,4.50]],2:[[1.64,4.58],[3.18,4.58],[4.12,4.46],[5.12,4.44]],3:[[1.64,4.58],[3.18,4.58],[4.12,4.46],[5.12,4.44]]};
const polygons=[[[2.80,2.35],[3.13,2.66],[3.34,2.43],[3.01,2.12],[2.80,2.35]],[[3.43,2.14],[4.16,2.79],[4.53,2.36],[3.80,1.70],[3.43,2.14]]];
function point(x,y,region){return [(x*50-region[0])*canvas.width/region[2],((9-y)*50-region[1])*canvas.height/region[3]];}
function line(pts,r,closed=false){ctx.beginPath();pts.forEach(([x,y],i)=>{let [a,b]=point(x,y,r);i?ctx.lineTo(a,b):ctx.moveTo(a,b);});if(closed)ctx.closePath();ctx.stroke();}
function overlay(i,r){if(!annotated)return;ctx.lineWidth=3;ctx.strokeStyle='#f5cf83';if(i>0){ctx.setLineDash([8,6]);line(traces[i],r);ctx.setLineDash([]);}if(i>=2)polygons.forEach(p=>line(p,r,true));}
function draw(){const l=+left.value,rr=+right.value,r=regions[+zoom.value];if(!imgs.every(im=>im.complete&&im.naturalWidth))return;canvas.height=Math.round(canvas.width*r[3]/r[2]);ctx.imageSmoothingEnabled=false;let x=canvas.width*swipe.value/100;
ctx.drawImage(imgs[rr],...r,0,0,canvas.width,canvas.height);overlay(rr,r);
ctx.save();ctx.beginPath();ctx.rect(0,0,x,canvas.height);ctx.clip();ctx.drawImage(imgs[l],...r,0,0,canvas.width,canvas.height);overlay(l,r);ctx.restore();
ctx.strokeStyle='white';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,canvas.height);ctx.stroke();
let km=+zoom.value===0?2:.5,scale=km*50*canvas.width/r[2];ctx.strokeStyle='white';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(25,canvas.height-24);ctx.lineTo(25+scale,canvas.height-24);ctx.stroke();ctx.fillStyle='white';ctx.font='bold 20px system-ui';ctx.fillText(km===2?'2 km':'500 m',25,canvas.height-35);ctx.fillText('↑ N',canvas.width-66,34);
document.querySelector('#dl').textContent=dates[l];document.querySelector('#dr').textContent=dates[rr];document.querySelector('#caption').textContent='Left: '+notes[l]+' Right: '+notes[rr];}
[left,right,zoom].forEach(e=>e.addEventListener('change',draw));swipe.addEventListener('input',draw);toggle.addEventListener('click',()=>{annotated=!annotated;toggle.setAttribute('aria-pressed',annotated);toggle.textContent=annotated?'Annotations on':'Annotations off';draw();});imgs.forEach(im=>im.onload=draw);draw();
</script></body></html>'''.replace('IMAGES',json.dumps(images))
(p/'index.html').write_text(html)
