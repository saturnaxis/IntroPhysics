const assert=require('node:assert/strict');
const {f,tangent,secant,interval}=require('../_static/interactives/kinematics-slope.js');
let checks=0;
for(let i=0;i<=80;i++)for(let j=0;j<=80;j++){
 const a=i/20,b=j/20;
 if(a===b)assert.equal(secant(a,b),null);
 else{
  for(const offset of [0,1])assert.ok(Math.abs(secant(a,b)-(f(b,offset)-f(a,offset))/(b-a))<1e-10);
  assert.ok(Math.abs(secant(a,b)-tangent((a+b)/2))<1e-12);
 }
 assert.ok(Math.abs(interval(a,b-a)-(b-a))<1e-12); checks++;
}
assert.equal(interval(0,-3),0);assert.equal(interval(4,3),0);
assert.equal(interval(1,-2),-1);assert.equal(interval(3,2),1);
assert.equal(tangent(0),4);assert.equal(tangent(2),0);assert.equal(tangent(4),-4);assert.equal(f(2,1),5);
console.log('Kinematics slope fixtures passed:',checks,'signed endpoint pairs');
// Exercise DOM event wiring without a rendering engine; browser geometry is a separate test.
const vm=require('node:vm'),fs=require('node:fs');
const script=fs.readFileSync(require('node:path').join(__dirname,'../_static/interactives/kinematics-slope.js'),'utf8');
for(const mode of ['position','acceleration']){
 const els=Object.fromEntries(['graph','heading','q','h','qv','hv','end','change','average','instant','reset'].map(id=>[id,{value:'',textContent:'',events:{},attrs:{},addEventListener(k,v){this.events[k]=v;},setAttribute(k,v){this.attrs[k]=v;}}]));
 els.q.value=1;els.h.value=1;
 vm.runInNewContext(script,{document:{getElementById:id=>els[id]},location:{search:'?mode='+mode},URLSearchParams});
 assert.equal(els.end.textContent,'Second time: 2.00 s');assert.equal(els.change.textContent,mode==='position'?'Change in position: 1.00 m':'Change in velocity: 1.00 m/s');
 assert.match(els.average.textContent,/1.00/);assert.match(els.instant.textContent,/2.00/);
 assert.match(els.graph.innerHTML,/x1="160.25"[^>]*x2="251.75"[^>]*stroke="#d97706" stroke-width="5"/);
 assert.equal(els.graph.innerHTML.split('stroke-width="2"/>').length-1,12);
 els.q.value=1.1;els.q.events.input();
 assert.match(els.graph.innerHTML,/x1="190.75"[^>]*x2="251.75"[^>]*stroke="#d97706" stroke-width="5"/);
 els.q.value=1;els.q.events.input();els.h.value=-.5;els.h.events.input();
 assert.match(els.average.textContent,/2.50/);
 els.h.value=0;els.h.events.input();assert.match(els.average.textContent,/undefined/);assert.doesNotMatch(els.graph.innerHTML,/data-handle="end"/);
 els.q.value=0;els.h.value=-1;els.q.events.input();assert.equal(els.h.value,0);
 assert.match(els.graph.innerHTML,/x1="84"[^>]*x2="129.75"[^>]*stroke="#d97706" stroke-width="5"/);
 els.q.value=4;els.q.events.input();assert.match(els.graph.innerHTML,/x1="526.25"[^>]*x2="572"[^>]*stroke="#d97706" stroke-width="5"/);
 els.reset.events.click();assert.equal(els.q.value,1);assert.equal(els.h.value,1);
 assert.match(els.graph.attrs['aria-label'],/Secant slope/);
}
console.log('Both activity DOM control fixtures passed');
