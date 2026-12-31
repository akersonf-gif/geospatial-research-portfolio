// Offline smoke test: verify the viewer's rendering calls, interactions and caption logic.
const vm=require('node:vm'),fs=require('node:fs'),assert=require('node:assert/strict');
const source=fs.readFileSync('index.html','utf8').match(/<script>([\s\S]*?)<\/script>/)[1];
let drawCalls=0;
const context=new Proxy({drawImage(){drawCalls++}},{get:(o,k)=>o[k]??(()=>{}),set:(o,k,v)=>(o[k]=v,true)});
const elements={};for(const [k,v] of Object.entries({left:0,right:3,zoom:0,swipe:50,labels:0,dl:0,dr:0,caption:0,map:0})){
 elements['#'+k]={value:String(v),textContent:'',width:1200,height:600,handlers:{},getContext:()=>context,addEventListener(n,f){this.handlers[n]=f},setAttribute(n,v){this[n]=v}};
}
class Image{constructor(){this.complete=true;this.naturalWidth=900;}}
vm.runInNewContext(source,{Image,document:{querySelector:s=>elements[s]}});
assert.match(elements['#caption'].textContent,/Pre-announcement/);assert.equal(elements['#map'].height,600);
elements['#zoom'].value='2';elements['#zoom'].handlers.change();assert.equal(elements['#map'].height,768);
elements['#left'].value='2';elements['#left'].handlers.change();assert.match(elements['#caption'].textContent,/Expanded/);
elements['#swipe'].value='75';elements['#swipe'].handlers.input();
elements['#labels'].handlers.click();assert.equal(elements['#labels']['aria-pressed'],false);
assert.ok(drawCalls>=10);console.log('PASS: viewer logic, date selection, detail focus, swipe, annotation toggle (mock canvas).');
