// Minimal DOM fixture: SVG visibility is inherited but display:none suppresses descendants.
const assert=require('node:assert/strict'), fs=require('node:fs'), vm=require('node:vm'), path=require('node:path');
for(const name of ['signed-motion','free-fall']){
 const base=path.join(__dirname,'../_static/interactives',name), html=fs.readFileSync(base+'.html','utf8'), nodes=new Map();
 function node(){return {attrs:{},listeners:{},value:'',setAttribute(k,v){this.attrs[k]=String(v)},getAttribute(k){return this.attrs[k]??null},addEventListener(k,f){this.listeners[k]=f},append(){},fire(k){this.listeners[k]()}};}
 for(const m of html.matchAll(/<[^>]+\bid="([^"]+)"[^>]*>/g)){const n=node();for(const a of m[0].matchAll(/([\w-]+)="([^"]*)"/g))n.setAttribute(a[1],a[2]);n.value=n.attrs.value??'';nodes.set(m[1],n);}
 const get=id=>{assert(nodes.has(id),id);return nodes.get(id)};
 vm.runInNewContext(fs.readFileSync(base+'.js','utf8'),{document:{getElementById:get,createElementNS:node}});
 const visible=id=>{const group=get('vectors'),child=get(id);return group.getAttribute('display')!=='none'&&(child.getAttribute('visibility')??group.getAttribute('visibility')??'visible')!=='hidden'};
 const hidden=()=>{assert.equal(get('vectorsToggle').getAttribute('aria-pressed'),'false');for(const id of ['vArrow','aArrow','vLabel','aLabel'])assert.equal(visible(id),false,`${name}: ${id} visible while off`)};
 get('vectorsToggle').fire('click');hidden();
 for(const [id,value] of (name==='signed-motion'?[['v0',0],['a',0],['t',0],['v0',-4],['a',2],['t',1]]:[['h',20],['v0',0],['t',1000],['v0',8],['t',300]])){get(id).value=value;get(id).fire('input');hidden();}
 if(name==='free-fall')for(const id of ['apex','impact']){get(id).fire('click');hidden();}
 get('graphsToggle').fire('click');hidden();get('vectorsToggle').fire('click');assert(visible('aArrow'));get('vectorsToggle').fire('click');hidden();get('reset').fire('click');assert.equal(get('vectorsToggle').getAttribute('aria-pressed'),'true');assert(visible('vArrow'));assert(visible('aArrow'));
 console.log(name+': toggle, redraw, events and reset PASS');
}
