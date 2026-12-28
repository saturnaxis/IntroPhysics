(() => {
 const areas=(initial,slope,lower,upper)=>{
  const f=t=>initial+slope*t,root=slope===0?Infinity:-initial/slope;
  const bounds=root>lower&&root<upper?[lower,root,upper]:[lower,upper],segments=[];
  let positive=0,negative=0;
  for(let i=1;i<bounds.length;i++){
   const l=bounds[i-1],r=bounds[i],area=(r-l)*(f(l)+f(r))/2;
   segments.push({l,r,area});positive+=Math.max(0,area);negative+=Math.min(0,area);
  }
  return {positive,negative,net:positive+negative,distance:positive-negative,segments};
 };
 if(typeof module!=='undefined') module.exports={areas};
 if(typeof document==='undefined') return;
 const $=id=>document.getElementById(id),X=t=>65+505*t/4,Y=q=>180-12.5*q;
 const attrs=(id,values)=>{for(const [k,v] of Object.entries(values)) $(id).setAttribute(k,v);};
 const ns='http://www.w3.org/2000/svg';
 function grid(tag,attributes,text){const el=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attributes)) el.setAttribute(k,v);if(text!==undefined) el.textContent=text;$('grid').append(el);}
 for(let q=-12;q<=12;q+=4){grid('line',{x1:65,x2:570,y1:Y(q),y2:Y(q),stroke:'currentColor',opacity:.15});grid('text',{x:55,y:Y(q)+5,'text-anchor':'end'},q);}
 for(let t=0;t<=4;t++){grid('line',{x1:X(t),x2:X(t),y1:30,y2:330,stroke:'currentColor',opacity:.15});grid('text',{x:X(t),y:350,'text-anchor':'middle'},t);}
 let mode='velocity';
 const fmt=(n,u)=>`${(Math.abs(n)<1e-9?0:n).toFixed(2)} ${u}`;
 function draw(){
  const initial=+$('initial').value,slope=+$('slope').value,l=+$('lower').value,r=+$('upper').value,f=t=>initial+slope*t;
  const result=areas(initial,slope,l,r),velocity=mode==='velocity',unit=velocity?'m':'m/s';
  attrs('curve',{x1:X(0),y1:Y(f(0)),x2:X(4),y2:Y(f(4))});
  for(const [id,t] of [['lower',l],['upper',r]]){attrs(id+'Line',{x1:X(t),x2:X(t)});attrs(id+'Point',{cx:X(t),cy:Y(f(t))});}
  for(const [id,sign] of [['positive',1],['negative',-1]]){
   const segment=result.segments.find(s=>s.area*sign>0);
   attrs(id,{points:segment?`${X(segment.l)},180 ${X(segment.l)},${Y(f(segment.l))} ${X(segment.r)},${Y(f(segment.r))} ${X(segment.r)},180`:''});
  }
  $('axisLabel').textContent=velocity?'v (m/s)':'a (m/s²)';$('initialLabel').textContent=velocity?'Initial velocity':'Initial acceleration';
  $('netLabel').textContent=velocity?'Displacement':'Change in velocity';$('distanceBox').hidden=!velocity;$('results').classList.toggle('three',!velocity);if(velocity) document.querySelector('.layout').after($('results'));else document.querySelector('.controls').append($('results'));
  for(const [id,n,u] of [['initialValue',initial,velocity?'m/s':'m/s²'],['slopeValue',slope,velocity?'m/s²':'m/s³'],['lowerValue',l,'s'],['upperValue',r,'s'],['positiveValue',result.positive,unit],['negativeValue',result.negative,unit],['netValue',result.net,unit],['distanceValue',result.distance,'m']]) $(id).textContent=fmt(n,u);
  $('explanation').textContent=velocity?'Displacement is the signed sum; distance is the sum of the magnitudes.':'Change in velocity is the signed sum of the areas under the acceleration graph.';
 }
 function select(value){mode=value;for(const m of ['velocity','acceleration']) $(m+'Mode').setAttribute('aria-pressed',String(m===mode));draw();}
 for(const m of ['velocity','acceleration']) $(m+'Mode').addEventListener('click',()=>select(m));
 for(const id of ['initial','slope','lower','upper']) $(id).addEventListener('input',()=>{if(+$('lower').value>+$('upper').value) $(id==='lower'?'upper':'lower').value=$(id).value;draw();});
 $('reset').addEventListener('click',()=>{for(const [id,value] of [['initial',4],['slope',-2],['lower',0],['upper',4]]) $(id).value=value;select('velocity');});
 draw();
})();
