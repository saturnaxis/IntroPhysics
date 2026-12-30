(() => {
 const g=9.81;
 const events=(h,v0)=>({apex:Math.max(0,v0/g),impact:(v0+Math.sqrt(v0*v0+2*g*h))/g});
 const motion=(h,v0,t)=>{
  const e=events(h,v0);t=Math.max(0,Math.min(t,e.impact));
  const y=t===e.impact?0:Math.max(0,h+v0*t-.5*g*t*t),v=v0-g*t;
  return {t,y,v,a:-g,state:t===e.impact?'Immediately before impact':Math.abs(v)<1e-9?'Momentarily at rest':v>0?'Moving upward':'Moving downward'};
 };
 const vector=(y,n,scale)=>({tip:y-n*scale,head:Math.min(10,Math.abs(n*scale)*.35),visible:Math.abs(n)>1e-9});
 if(typeof module!=='undefined') module.exports={events,motion,vector,g};
 if(typeof document==='undefined') return;
 const $=id=>document.getElementById(id),Y=y=>320-9*y,T=t=>310+67.5*t;
 const attrs=(id,values)=>{for(const [k,v] of Object.entries(values)) $(id).setAttribute(k,v);};
 const fmt=(n,u)=>`${(Math.abs(n)<1e-9?0:n).toFixed(2)} ${u}`;
 const ns='http://www.w3.org/2000/svg';
 function tick(group,x,y,label,anchor='end'){
  const el=document.createElementNS(ns,'text');el.setAttribute('x',x);el.setAttribute('y',y);el.setAttribute('text-anchor',anchor);el.textContent=label;$(group).append(el);
 }
 for(let y=0;y<=30;y+=5){tick('heightTicks',32,Y(y)+4,y);tick('graphTicks',304,Y(y)+4,y);}
 for(let t=0;t<=4;t++) tick('graphTicks',T(t),338,t,'middle');
 let exact=null;
 function draw(){
  const h=+$('h').value,v0=+$('v0').value,e=events(h,v0),s=motion(h,v0,exact===null?+$('t').value/1000*e.impact:exact),cy=Y(s.y);
  attrs('object',{cy});
  for(const [id,n,scale] of [['v',s.v,3],['a',s.a,3.8]]){
   const q=vector(cy,n,scale);attrs(id+'Arrow',{y1:cy,y2:q.tip,visibility:q.visible?'visible':'hidden'});attrs(id+'h',{markerWidth:q.head,markerHeight:q.head});attrs(id+'Label',{y:cy+(q.tip-cy)/2-4});$(id+'Label').textContent=q.visible?id:id+' = 0';
  }
  attrs('curve',{d:Array.from({length:101},(_,i)=>{const q=motion(h,v0,e.impact*i/100);return `${i?'L':'M'}${T(q.t)} ${Y(q.y)}`;}).join(' ')});
  attrs('point',{cx:T(s.t),cy});attrs('cursor',{x1:T(s.t),x2:T(s.t),y1:50,y2:320});
  for(const [id,n,u] of [['hValue',h,'m'],['v0Value',v0,'m/s'],['tValue',s.t,'s'],['position',s.y,'m'],['velocity',s.v,'m/s'],['acceleration',s.a,'m/s²']]) $(id).textContent=fmt(n,u);
  $('t').setAttribute('aria-valuetext',fmt(s.t,'s'));$('state').textContent=s.state;$('apex').disabled=v0<=0;
 }
 function toggle(id,on){$(id+'Toggle').setAttribute('aria-pressed',String(on));if(id==='vectors') $(id).setAttribute('display',on?'inline':'none');else $(id).setAttribute('visibility',on?'visible':'hidden');if(id==='graphs') $('scene').setAttribute('viewBox',on?'0 0 600 400':'0 0 285 400');}
 for(const id of ['vectors','graphs']) $(id+'Toggle').addEventListener('click',()=>toggle(id,$(id+'Toggle').getAttribute('aria-pressed')!=='true'));
 for(const id of ['h','v0','t']) $(id).addEventListener('input',()=>{exact=null;draw();});
 for(const id of ['apex','impact']) $(id).addEventListener('click',()=>{const e=events(+$('h').value,+$('v0').value);exact=e[id];$('t').value=Math.round(1000*exact/e.impact);draw();});
 $('reset').addEventListener('click',()=>{for(const [id,n] of [['h',10],['v0',8],['t',300]]) $(id).value=n;exact=null;toggle('vectors',true);toggle('graphs',true);draw();});
 toggle('graphs',true);draw();
})();
