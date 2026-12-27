(function(root){
 const f=(t,offset=0)=>4*t-t*t+offset;
 const tangent=t=>4-2*t;
 const secant=(a,b)=>4-a-b;
 if(typeof module!=='undefined') module.exports={f,tangent,secant};
 if(typeof document==='undefined') return;
 const mode=new URLSearchParams(location.search).get('mode')==='acceleration';
 const offset=mode?0:1, quantity=mode?'Velocity':'Position', unit=mode?'m/s²':'m/s';
 const $=id=>document.getElementById(id), X=t=>75+125*t,Y=y=>280-45*(y-offset);
 $('heading').textContent=quantity+' and slope';
 function draw(){
  const a=+$('a').value,b=+$('b').value,q=+$('q').value;
  const line=(x1,y1,x2,y2,color,dash='')=>`<line x1="${X(x1)}" y1="${Y(y1)}" x2="${X(x2)}" y2="${Y(y2)}" stroke="${color}" stroke-width="2.5" stroke-dasharray="${dash}"/>`;
  const dot=(t,y,r=4)=>`<circle cx="${X(t)}" cy="${Y(y)}" r="${r}" fill="#2678b8"/>`;
  let svg='';
  for(let i=0;i<=4;i++){svg+=line(i,offset,i,offset+4,'#aaa','2 4')+line(0,offset+i,4,offset+i,'#aaa','2 4');svg+=`<text x="${X(i)}" y="305" text-anchor="middle">${i}</text><text x="62" y="${Y(offset+i)+5}" text-anchor="end">${offset+i}</text>`;}
  svg+=line(0,offset,4,offset,'currentColor')+line(0,offset,0,offset+4.5,'currentColor');
  let points=[];for(let i=0;i<=160;i++){let t=i/40;points.push(`${X(t)},${Y(f(t,offset))}`);}
  svg+=`<polyline points="${points.join(' ')}" fill="none" stroke="#2678b8" opacity=".5" stroke-width="2.5"/>`;
  for(let i=0;i<=16;i++)svg+=dot(i/4,f(i/4,offset));
  svg+=line(a,f(a,offset),b,f(b,offset),'#777','7 4')+line(a,f(a,offset),b,f(a,offset),'#777','2 4')+line(b,f(a,offset),b,f(b,offset),'#777','2 4');
  let l=Math.max(0,q-.5),r=Math.min(4,q+.5);svg+=line(l,f(q,offset)+tangent(q)*(l-q),r,f(q,offset)+tangent(q)*(r-q),'#d97706')+dot(q,f(q,offset),6);
  $('graph').innerHTML=`<g fill="currentColor" font-size="17">${svg}<text x="325" y="335" text-anchor="middle">Time (s)</text><text transform="translate(20 175) rotate(-90)" text-anchor="middle">${quantity} (${mode?'m/s':'m'})</text></g>`;
  $('av').textContent=a.toFixed(2);$('bv').textContent=b.toFixed(2);$('qv').textContent=q.toFixed(2);
  $('result').textContent=`Secant slope: ${secant(a,b).toFixed(2)} ${unit}; tangent slope: ${tangent(q).toFixed(2)} ${unit}`;
 }
 for(const id of ['a','b','q']) $(id).addEventListener('input',()=>{if(+$('a').value>=+$('b').value){if(id==='a')$('b').value=+$('a').value+.25;else $('a').value=+$('b').value-.25;}draw();});
 $('reset').addEventListener('click',()=>{$('a').value=2;$('b').value=4;$('q').value=3;draw();});draw();
})(typeof globalThis!=='undefined'?globalThis:this);
