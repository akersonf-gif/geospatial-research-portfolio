const vm=require('node:vm'), fs=require('node:fs'), assert=require('node:assert/strict');
const s=fs.readFileSync('index.html','utf8').match(/<script>([\s\S]*?)<\/script>/)[1];
const els={};const context=new Proxy({}, {get:(o,k)=>o[k]??(()=>{}),set:(o,k,v)=>(o[k]=v,true)});
for(const k of ['map','curve','level','slider','note','area','volume','depth','lo','hi','dry'])els[k]={value:'1750',textContent:'',width:640,height:260,getContext:()=>context,addEventListener(n,f){this[n]=f}};
class Image{constructor(){this.complete=false;this.naturalWidth=0}}
vm.runInNewContext(s,{Image,document:{getElementById:k=>els[k]},atob,Uint8Array,Int16Array,Math});
assert.equal(els.area.textContent,'409.4');els.lo.onclick();assert.equal(els.area.textContent,'215.4');els.dry.onclick();assert.equal(els.area.textContent,'—');els.slider.value=1748;els.slider.input();assert.equal(els.area.textContent,'399.5');console.log('PASS: viewer water level, preset controls, full-resolution statistics and dry mode (mock canvas).');
