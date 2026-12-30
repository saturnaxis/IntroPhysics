/* I01: exact Figure 4.3 trajectory and orthographic camera. */
(function(){
'use strict';
const az=-28*Math.PI/180, el=15*Math.PI/180;
const r=t=>[1.5+1.7*t,.8+2.8*t,2.6+2.4*t-1.6*t*t];
const project=([x,y,z])=>[-Math.sin(az)*x+Math.cos(az)*y,-Math.sin(el)*Math.cos(az)*x-Math.sin(el)*Math.sin(az)*y+Math.cos(el)*z];
const sub=(a,b)=>a.map((x,i)=>x-b[i]);
const norm=a=>Math.hypot(...a);
function state(h){if(!Number.isFinite(h)||h<.0001||h>1)throw RangeError('Interval must be 0.0001–1 s');const p=r(0),q=r(h),d=sub(q,p),avg=[1.7,2.8,2.4-1.6*h],v=[1.7,2.8,2.4];return {p,q,d,avg,v,error:norm(sub(avg,v))};}
if(typeof module!=='undefined')module.exports={r,project,state,norm};
if(typeof document==='undefined')return;
const $=id=>document.getElementById(id), h=$('h'), compare=$('compare');
const xy=p=>{const [x,y]=project(p);return [40+72*x,335-72*y]};
const line=(a,b,c,extra='')=>`<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" class="${c}" ${extra}/>`;
const arrow=(a,b,c,extra='')=>line(a,b,c,`marker-end="url(#${c})" ${extra}`);
const dot=(p,c)=>`<circle cx="${p[0]}" cy="${p[1]}" r="3.5" class="${c}"/>`;
const label=(p,s,dx=0,dy=0)=>`<text x="${p[0]+dx}" y="${p[1]+dy}">${s}</text>`;
const add=(a,b,k=1)=>a.map((x,i)=>x+k*b[i]);
function render(){const t=Math.max(.0001,10**(Number(h.value)/100)),s=state(t),o=xy([0,0,0]),p=xy(s.p),q=xy(s.q);let g='';
for(const [a,n] of [[[4.3,0,0],'x'],[[0,4.5,0],'y'],[[0,0,4.1],'z']])g+=arrow(o,xy(a),'axis')+label(xy(a),n,5,-5);
g+=`<polyline class="path" points="${Array.from({length:161},(_,i)=>xy(r(-.12+1.32*i/160)).join(',')).join(' ')}"/>`;
g+=arrow(o,q,'position','stroke-dasharray="5 4"')+arrow(o,p,'position')+arrow(p,xy(add(s.p,s.v,.57)),'tangent')+(Math.hypot(...sub(q,p))<4?line(p,q,'chord'):arrow(p,q,'chord'))+dot(o,'point')+dot(p,'point')+dot(q,'endpoint');
g+=label(o,'O',-17,18)+label(p,'P₁',-25,-10)+label(q,'P₂',9,17);
$('geometry').innerHTML=g;
const origin=[18,145], end=v=>{const [x,y]=project(v);return [origin[0]+45*x,origin[1]-45*y]};
$('velocity').innerHTML=arrow(origin,end(s.v),'tangent')+arrow(origin,end(s.avg),'chord','stroke-dasharray="5 3"')+dot(origin,'point');
$('comparison').style.display=compare.getAttribute('aria-pressed')==='true'?'':'none';
h.setAttribute('aria-valuetext',t.toFixed(4)+' s');$('interval').textContent=t.toFixed(4)+' s';for(const [id,value] of [['average',norm(s.avg).toFixed(3)],['instant',norm(s.v).toFixed(3)],['error',s.error.toFixed(5)]]) $(id).innerHTML=value+' <span class="unit">m/s</span>';}
h.addEventListener('input',render);compare.addEventListener('click',()=>{const show=compare.getAttribute('aria-pressed')!=='true';compare.setAttribute('aria-pressed',String(show));render()});$('reset').addEventListener('click',()=>{h.value='0';compare.setAttribute('aria-pressed','true');render()});render();
})();
