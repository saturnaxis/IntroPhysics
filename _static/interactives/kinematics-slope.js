(function(){
 const f=(t,offset=0)=>4*t-t*t+offset;
 const tangent=t=>4-2*t;
 // At zero elapsed time the difference quotient is undefined, not the derivative.
 const secant=(a,b)=>a===b?null:4-a-b;
 const clamp=(n,lo,hi)=>Math.max(lo,Math.min(hi,n));
 const interval=(q,h)=>Math.round(clamp(h,-q,4-q)*100)/100 || 0;
 if(typeof module!=='undefined') module.exports={f,tangent,secant,interval};
 if(typeof document==='undefined') return;
 const mode=new URLSearchParams(location.search).get('mode')==='acceleration';
 const offset=mode?0:1, quantity=mode?'Velocity':'Position', unit=mode?'m/s²':'m/s';
 const $=id=>document.getElementById(id), X=t=>84+122*t,Y=y=>293-52*(y-offset);
 $('heading').textContent=quantity+' and slope';
 const svg=$('graph'), qInput=$('q'), hInput=$('h');
 function draw(){
  const q=+qInput.value,h=interval(q,+hInput.value), b=Math.round((q+h)*100)/100;
  hInput.min=-q;hInput.max=4-q;hInput.value=h;
  const yq=f(q,offset),yb=f(b,offset);
  const line=(x1,y1,x2,y2,color,dash='',width=2.5)=>`<line x1="${X(x1)}" y1="${Y(y1)}" x2="${X(x2)}" y2="${Y(y2)}" stroke="${color}" stroke-width="${width}" stroke-dasharray="${dash}"/>`;
  const dot=(t,y,r=4)=>`<circle cx="${X(t)}" cy="${Y(y)}" r="${r}" fill="#2678b8"/>`;
  let markup='';
  for(let i=0;i<=4;i++){
   markup+=line(i,offset,i,offset+4,'#999','2 4',1)+line(0,offset+i,4,offset+i,'#999','2 4',1);
   markup+=`<path d="M${X(i)},293 v7 M84,${Y(offset+i)} h-7" stroke="currentColor" stroke-width="3"/><text x="${X(i)}" y="325" text-anchor="middle">${i}</text><text x="70" y="${Y(offset+i)+6}" text-anchor="end">${offset+i}</text>`;
  }
  for(let i=1;i<16;i++){
   if(i%4===0)continue;
   const t=i/4;
   markup+=`<path d="M${X(t)},293 v4 M84,${Y(offset+t)} h-4" stroke="currentColor" stroke-width="2"/>`;
  }
  markup+=line(0,offset,4,offset,'currentColor')+line(0,offset,0,offset+4.5,'currentColor');
  let points=[];for(let i=0;i<=160;i++){let t=i/40;points.push(`${X(t)},${Y(f(t,offset))}`);}
  markup+=`<polyline points="${points.join(' ')}" fill="none" stroke="#2678b8" opacity=".5" stroke-width="2.5"/>`;
  for(let i=0;i<=16;i++)markup+=dot(i/4,f(i/4,offset));
  if(h!==0)markup+=line(q,yq,b,yb,'#777','7 4',3)+line(q,yq,b,yq,'#777','2 4',1.5)+line(b,yq,b,yb,'#777','2 4',1.5);
  // Clip the tangent to the plot, so steep endpoint tangents cannot obscure labels.
  const l=Math.max(0,(Math.ceil(q*4)-1)/4-.125),r=Math.min(4,(Math.floor(q*4)+1)/4+.125);
  markup+=`<g clip-path="url(#plot-clip)">${line(l,yq+tangent(q)*(l-q),r,yq+tangent(q)*(r-q),'#d97706','',5)}</g>`;
  if(h!==0)markup+=`<circle cx="${X(b)}" cy="${Y(yb)}" r="8" fill="none" stroke="#777" stroke-width="3"/>`;
  markup+=`<circle cx="${X(q)}" cy="${Y(yq)}" r="7" fill="#d97706"/><circle class="handle" data-handle="base" cx="${X(q)}" cy="${Y(yq)}" r="15" fill="transparent"/>`;
  if(h!==0)markup+=`<circle class="handle" data-handle="end" cx="${X(b)}" cy="${Y(yb)}" r="15" fill="transparent"/>`;
  svg.innerHTML=`<defs><clipPath id="plot-clip"><rect x="84" y="45" width="488" height="248"/></clipPath></defs><g fill="currentColor" font-size="20">${markup}<text x="328" y="360" text-anchor="middle">Time (s)</text><text transform="translate(23 168) rotate(-90)" text-anchor="middle">${quantity} (${mode?'m/s':'m'})</text></g>`;
  $('qv').textContent=q.toFixed(2);$('hv').textContent=h.toFixed(2);
  qInput.setAttribute('aria-valuetext',q.toFixed(2)+' seconds');hInput.setAttribute('aria-valuetext',h.toFixed(2)+' seconds');
  $('end').textContent=`Second time: ${b.toFixed(2)} s`;
  $('change').textContent=`Change in ${quantity.toLowerCase()}: ${(yb-yq).toFixed(2)} ${mode?'m/s':'m'}`;
  $('average').textContent=h===0?'Secant slope: undefined (h = 0)':`Secant slope: ${secant(q,b).toFixed(2)} ${unit}`;
  $('instant').textContent=`Tangent slope: ${tangent(q).toFixed(2)} ${unit}`;
  svg.setAttribute('aria-label',quantity+' model. '+$('average').textContent+'; '+$('instant').textContent+'. Adjust the points with the time sliders.');
 }
 qInput.addEventListener('input',draw);hInput.addEventListener('input',draw);
 $('reset').addEventListener('click',()=>{qInput.value=1;hInput.min=-1;hInput.max=3;hInput.value=1;draw();});
 let drag=null;
 svg.addEventListener('pointerdown',e=>{const handle=e.target.dataset.handle;if(!handle)return;drag=handle;svg.setPointerCapture(e.pointerId);e.preventDefault();});
 svg.addEventListener('pointermove',e=>{if(!drag)return;const p=svg.createSVGPoint();p.x=e.clientX;p.y=e.clientY;const local=p.matrixTransform(svg.getScreenCTM().inverse());const t=clamp(Math.round((local.x-84)/122*20)/20,0,4);if(drag==='base')qInput.value=t;else hInput.value=interval(+qInput.value,t-+qInput.value);draw();});
 for(const event of ['pointerup','pointercancel','lostpointercapture'])svg.addEventListener(event,()=>{drag=null;});
 draw();
})();
