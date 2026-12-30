const assert=require('assert'),fs=require('fs'),vm=require('vm');
for(const name of ['projectile-components','uniform-circular','relative-frames']){
 const els={},events={},win={},media={},queue=new Map();let seq=0;
 const defaults={vx:14,vy:14.7,time:0,radius:2,speed:4,phase:45};
 const element=id=>els[id]??=( {value:defaults[id]??0,style:{},attrs:{'aria-pressed':'true'},addEventListener(k,f){this['on'+k]=f},setAttribute(k,v){this.attrs[k]=v},getAttribute(k){return this.attrs[k]}} );
 const doc={hidden:false,getElementById:element,addEventListener(k,f){events[k]=f}};
 const pref={matches:true,addEventListener(k,f){media[k]=f}};
 vm.runInNewContext(fs.readFileSync(__dirname+'/../_static/interactives/'+name+'.js','utf8'),{document:doc,window:{matchMedia:q=>{assert.equal(q,'(prefers-reduced-motion: reduce)');return pref},addEventListener(k,f){win[k]=f}},requestAnimationFrame:f=>{queue.set(++seq,f);return seq},cancelAnimationFrame:i=>queue.delete(i)});
 const play=()=>element('play').onclick();const paused=()=>{assert.equal(queue.size,0);assert.equal(element('play').textContent,'Play');assert.equal(element('play').attrs['aria-pressed'],'false')};
 assert.equal(queue.size,0);play();assert.equal(queue.size,1);media.change({matches:true});paused();media.change({matches:false});paused();play();doc.hidden=true;events.visibilitychange();paused();play();paused();doc.hidden=false;events.visibilitychange();paused();play();win.pagehide();paused();play();element('reset').onclick();paused();play();play();paused();console.log(name+' lifecycle passed');
}
