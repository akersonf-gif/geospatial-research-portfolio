const assert=require('node:assert/strict'), fs=require('node:fs'), vm=require('node:vm'), path=require('node:path')
const file=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8')
const buttons=[...file.matchAll(/<button aria-pressed="([^"]+)" data-filter="([^"]+)"/g)].map((m)=>({dataset:{filter:m[2]},pressed:m[1],setAttribute(_,v){this.pressed=v},addEventListener(_,fn){this.click=fn}}))
const cards=[...file.matchAll(/<article class="card" data-kind="([^"]+)"/g)].map(m=>({dataset:{kind:m[1]},hidden:false}))
vm.runInNewContext(file.match(/<script>([\s\S]+)<\/script>/)[1],{document:{querySelectorAll(sel){return sel==='[data-filter]'?buttons:cards}}})
for(let i=0;i<buttons.length;i++){buttons[i].click();assert.equal(cards.filter(c=>!c.hidden).length,[4,2,1,1][i]);assert.equal(buttons.filter(b=>b.pressed==='true').length,1)}
assert.equal(cards.length,4)
console.log('Filter logic and initial evidence-card counts pass.')
