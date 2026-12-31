const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const doc=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const els={};
function get(id){return els[id]||(els[id]={value:'',options:[],add(x){this.options.push(x)},innerHTML:'',textContent:''})}
vm.runInNewContext(doc.match(/<script>([\s\S]+)<\/script>/)[1],{document:{getElementById:get},Option:function(label,value){this.label=label;this.value=value}});
assert.equal(get('a').options.length,7);assert.equal(get('result').textContent,'0.89');
get('a').value=0;get('b').value=0;get('a').onchange();
assert.equal(get('result').textContent,'0.00');
assert.equal((get('table').innerHTML.match(/<tr>/g)||[]).length,6);
get('b').value=3;get('b').onchange();assert.equal(get('result').textContent,'4.64');
console.log('Dashboard pair picker: 7 options, initial closest pair 0.89, identical pair 0.00, comparison 4.64; six elemental rows verified.');
