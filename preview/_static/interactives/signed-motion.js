(() => {
 const motion=(v0,a,t)=>{
  const x=v0*t+.5*a*t*t,v=v0+a*t;
  const state=Math.abs(v)<1e-9?(a===0?'At rest':'Momentarily at rest'):a===0?'Constant velocity':v*a>0?'Speeding up':'Slowing down';
  return {x,v,a,state};
 };
 const vectorGeometry=(cx,n,scale)=>{
  const length=Math.abs(n*scale),head=Math.min(10,length*.35),tip=cx+n*scale;
  return {tip,head,visible:Math.abs(n)>=1e-9};
 };
 if(typeof module!=='undefined') module.exports={motion,vectorGeometry};
 if(typeof document==='undefined') return;
 const $=id=>document.getElementById(id), X=x=>300+17*x, T=t=>65+245*t, Y=v=>240-5.625*v;
 const attrs=(id,values)=>{for(const [key,value] of Object.entries(values)) $(id).setAttribute(key,value);};
 for(let x=-15;x<=15;x+=5){
  const ns='http://www.w3.org/2000/svg',line=document.createElementNS(ns,'line'),text=document.createElementNS(ns,'text');
  for(const [k,v] of Object.entries({x1:X(x),x2:X(x),y1:128,y2:138,stroke:'currentColor'})) line.setAttribute(k,v);
  text.setAttribute('x',X(x));text.setAttribute('y',155);text.setAttribute('text-anchor','middle');text.textContent=x;
  $('ticks').append(line,text);
 }
 const fmt=(n,unit)=>`${(Math.abs(n)<1e-9?0:n).toFixed(2)} ${unit}`;
 function draw(){
  const v0=+$('v0').value,a=+$('a').value,t=+$('t').value,{x,v,state}=motion(v0,a,t),cx=X(x);
  attrs('cart',{transform:`translate(${cx} 0)`});
  for(const [id,n,scale] of [['v',v,11],['a',a,36]]){
   const {tip,head,visible}=vectorGeometry(cx,n,scale);
   attrs(id+'Arrow',{x1:cx,x2:tip,visibility:visible?'visible':'hidden'});
   attrs(id+'head',{markerWidth:head,markerHeight:head,visibility:visible?'visible':'hidden'});
   attrs(id+'Label',{x:cx+n*scale/2});$(id+'Label').textContent=Math.abs(n)<1e-9?id+' = 0':id;
  }
  attrs('curve',{x1:T(0),y1:Y(v0),x2:T(2),y2:Y(v0+2*a)});attrs('point',{cx:T(t),cy:Y(v)});
  for(const [id,n,unit] of [['v0Value',v0,'m/s'],['aValue',a,'m/s²'],['tValue',t,'s'],['position',x,'m'],['velocity',v,'m/s'],['acceleration',a,'m/s²']]) $(id).textContent=fmt(n,unit);
  $('state').textContent=state;
 }
 function toggle(id,on){$(id+'Toggle').setAttribute('aria-pressed',String(on));if(id==='vectors') $(id).setAttribute('display',on?'inline':'none');else $(id).setAttribute('visibility',on?'visible':'hidden');if(id==='graphs') $('motionDisplay').setAttribute('viewBox',on?'0 0 600 320':'0 0 600 185');}
 for(const id of ['vectors','graphs']) $(id+'Toggle').addEventListener('click',()=>toggle(id,$(id+'Toggle').getAttribute('aria-pressed')!=='true'));
 for(const id of ['v0','a','t']) $(id).addEventListener('input',draw);
 $('reset').addEventListener('click',()=>{for(const [id,value] of [['v0',4],['a',-2],['t',1]]) $(id).value=value;toggle('vectors',true);toggle('graphs',false);draw();});
 draw();
})();
