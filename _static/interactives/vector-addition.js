'use strict';
const VectorAddition = (() => {
  const clean = x => Math.abs(x) < 1e-10 ? 0 : x;
  const polar = (m,a) => [clean(m*Math.cos(a*Math.PI/180)),clean(m*Math.sin(a*Math.PI/180))];
  function solve(ma,aa,mb,ab,op) {
    if (![ma,aa,mb,ab].every(Number.isFinite)||ma<0||mb<0||!['add','sub'].includes(op)) throw new RangeError('Invalid vector inputs');
    const a=polar(ma,aa), b=polar(mb,ab), c=b.map(x=>clean(op==='sub'?-x:x));
    const r=a.map((x,i)=>clean(x+c[i])), magnitude=Math.hypot(...r);
    return {a,b,c,r,magnitude,direction:magnitude===0?null:Math.atan2(r[1],r[0])*180/Math.PI};
  }
  return {solve};
})();
if(typeof module!=='undefined') module.exports=VectorAddition;
if(typeof document!=='undefined') {
  const $=id=>document.getElementById(id), ids=['ma','aa','mb','ab','operation','method'];
  const p=v=>[180+14*v[0],180-14*v[1]], zero=[0,0];
  const fmt=x=>(x.toFixed(2)==="-0.00"?"0.00":x.toFixed(2));
  let values=[4,0,3,90], active=null, last=null, pending=null, frame=0;
  const plot=$('plot');
  function render(){syncControls();
    const s=VectorAddition.solve(...values,$('operation').value), method=$('method').value, sub=$('operation').value==='sub';

    const g=$('construction');let cursor=0;const occupied=[[332,160,360,184],[180,0,205,26],[235,182,265,204],[95,182,125,204]];const shafts=[];for(let k=-12;k<=12;k+=2)if(k)occupied.push([180+14*k-10,183,180+14*k+10,198],[150,180-14*k-6,174,180-14*k+6]);
    function el(tag,attrs){let e=g.children[cursor++];if(!e||e.localName!==tag){const n=document.createElementNS('http://www.w3.org/2000/svg',tag);if(e)e.replaceWith(n);else g.append(n);e=n;}for(const a of [...e.attributes])if(!(a.name in attrs))e.removeAttribute(a.name);for(const [k,v] of Object.entries(attrs))if(e.getAttribute(k)!==String(v))e.setAttribute(k,v);return e;}
    function line(a,b,color,width,dash=''){el('path',{d:`M${p(a).join(' ')} L${p(b).join(' ')}`,stroke:color,'stroke-width':width,'stroke-dasharray':dash,fill:'none'});}
    function arrow(a,b,color,width,dash=''){const q=p(a),t=p(b),dx=t[0]-q[0],dy=t[1]-q[1],len=Math.hypot(dx,dy);if(len<1e-8){el('circle',{cx:q[0],cy:q[1],r:4,fill:'none',stroke:color,'stroke-width':2});return;}line(a,b,color,width,dash);const h=Math.min(10,len*.45),ux=dx/len,uy=dy/len;el('path',{d:`M${t[0]-h*ux+h*.55*uy} ${t[1]-h*uy-h*.55*ux} L${t.join(' ')} L${t[0]-h*ux-h*.55*uy} ${t[1]-h*uy+h*.55*ux}`,stroke:color,'stroke-width':width,fill:'none','stroke-linejoin':'round'});shafts.push([q,t]);}
    function label(a,b,name,color){const q=p(a),t=p(b),x=(q[0]+t[0])/2,y=(q[1]+t[1])/2,w=name.length*9+8;let best=null;for(const radius of [16,26,38,52,70])for(let i=0;i<12;i++){const angle=i*Math.PI/6,xx=x+radius*Math.cos(angle),yy=y+radius*Math.sin(angle),box=[xx-w/2,yy-9,xx+w/2,yy+9];if(box[0]<5||box[1]<5||box[2]>355||box[3]>355||occupied.some(o=>box[0]<o[2]&&box[2]>o[0]&&box[1]<o[3]&&box[3]>o[1]))continue;let score=radius;for(const [u,v] of shafts){const dx=v[0]-u[0],dy=v[1]-u[1],f=Math.max(0,Math.min(1,((xx-u[0])*dx+(yy-u[1])*dy)/(dx*dx+dy*dy)));if(Math.hypot(xx-u[0]-f*dx,yy-u[1]-f*dy)<w/2+5)score+=100;}if(!best||score<best.score)best={xx,yy,box,score};}if(best){occupied.push(best.box);el('text',{x:best.xx,y:best.yy,fill:color,'text-anchor':'middle','dominant-baseline':'central','font-style':'italic'}).textContent=name;}}
    if(method==='para'){line(s.a,s.r,'var(--line)',1.4,'4 4');line(s.c,s.r,'var(--line)',1.4,'4 4');}
    if(method==='comp'){line(zero,[s.r[0],0],'var(--r)',1.5,'3 3');line([s.r[0],0],s.r,'var(--r)',1.5,'3 3');}
    const start=method==='head'?s.a:zero,end=method==='head'?s.r:s.c;
    const vectors=[[zero,s.r,'R','var(--r)',5,''],[zero,s.a,'A','var(--a)',2.5,''],[start,end,sub?'−B':'B','var(--b)',2.5,'6 3']];
    for(const [a,b,n,c,w,d] of vectors)arrow(a,b,c,w,d);
    for(const [a,b,n,c] of vectors)label(a,b,n,c);
    for(const [i,v] of [s.a,end].entries()){const q=p(v);el('circle',{cx:q[0],cy:q[1],r:6,fill:'none',stroke:i?'var(--b)':'var(--a)','stroke-width':active?.i===i?2.5:1});}while(g.children.length>cursor)g.lastElementChild.remove();
    $('rx').textContent=fmt(s.r[0]);$('ry').textContent=fmt(s.r[1]);$('magnitude').textContent=fmt(s.magnitude);$('direction').textContent=s.direction===null?'Undefined':fmt(s.direction).replace('-','−')+'°';
    $('special').textContent=s.magnitude===0?'The resultant is zero; its direction is undefined.':(values[0]===0||values[2]===0?'A zero vector is shown as a circle.':'');
    $('explanation').textContent='Drag either vector tip. '+({head:'Translate the second vector to the head of A.',para:'The diagonal of the parallelogram is the resultant.',comp:`Add signed components: (${fmt(s.a[0])}, ${fmt(s.a[1])}) + (${fmt(s.c[0])}, ${fmt(s.c[1])}).`})[method]+(sub?' Subtraction uses −B.':'');
  }
  function valid(){return ids.slice(0,4).every(id=>$(id).value.trim()!==''&&$(id).validity.valid);}
  function sync(){values.forEach((v,i)=>$(ids[i]).value=fmt(v));}
  function syncControls(){for(const id of ['operation','method'])document.querySelectorAll(`[data-select="${id}"]`).forEach(e=>{const v=String(e.dataset.value===$(id).value);if(e.getAttribute('aria-pressed')!==v)e.setAttribute('aria-pressed',v);});}
  document.querySelectorAll('[data-select]').forEach(e=>e.addEventListener('click',()=>{$(e.dataset.select).value=e.dataset.value;syncControls();render();}));
  for(const [i,id] of ids.entries())$(id).addEventListener('input',()=>{if(i>=4||($(id).value.trim()!==''&&$(id).validity.valid)){if(i<4&&$(id).value!==fmt(values[i]))values[i]=Number($(id).value);$('error').textContent='';render();}else $('error').textContent='Enter a magnitude from 0 to 6 and an angle from −180 to 180.';});
  for(const id of ids.slice(0,4))$(id).addEventListener('blur',()=>{sync();$('error').textContent='';render();});
  function local(e){const q=new DOMPoint(e.clientX,e.clientY).matrixTransform(plot.getScreenCTM().inverse());return [(q.x-180)/14,(180-q.y)/14];}
  function update(e){if(!active)return;const q=local(e),s=VectorAddition.solve(...values,$('operation').value),base=active.i===1&&$('method').value==='head'?s.a:zero,sign=active.i===1&&$('operation').value==='sub'?-1:1;const x=sign*(q[0]-base[0]-active.delta[0]),y=sign*(q[1]-base[1]-active.delta[1]),m=Math.hypot(x,y),j=2*active.i;values[j]=Math.min(6,m);if(m>1e-10)values[j+1]=Math.atan2(y,x)*180/Math.PI;sync();render();}
  plot.addEventListener('pointerdown',e=>{if(active||e.button!==0)return;const q=local(e),s=VectorAddition.solve(...values,$('operation').value),tips=[s.a,$('method').value==='head'?s.r:s.c],dist=tips.map(t=>Math.hypot(q[0]-t[0],q[1]-t[1])),scale=Math.hypot(plot.getScreenCTM().a,plot.getScreenCTM().b)*14;if(Math.min(...dist)*scale>22)return;const i=Math.hypot(tips[0][0]-tips[1][0],tips[0][1]-tips[1][1])*scale<=12?(last===0?1:0):dist[0]<dist[1]?0:1;last=i;active={i,id:e.pointerId,delta:q.map((v,j)=>v-tips[i][j])};e.preventDefault();plot.setPointerCapture(e.pointerId);render();});
  window.addEventListener('pointermove',e=>{if(active?.id!==e.pointerId)return;if(e.cancelable)e.preventDefault();pending=e;if(!frame)frame=requestAnimationFrame(()=>{frame=0;if(pending)update(pending);pending=null;});},{capture:true,passive:false});
  function finish(e){if(active?.id!==e.pointerId)return;if(frame)cancelAnimationFrame(frame);frame=0;if(e.type==='pointerup')update(e);pending=null;active=null;render();}
  for(const event of ['pointerup','pointercancel','lostpointercapture'])(event==='lostpointercapture'?plot:window).addEventListener(event,finish,true);
  $('reset').addEventListener('click',()=>{values=[4,0,3,90];sync();$('operation').value='add';$('method').value='head';$('error').textContent='';render();});$('reset').click();
}
