'use strict';
const prefixes=[[-30,'quecto','q'],[-27,'ronto','r'],[-24,'yocto','y'],[-21,'zepto','z'],[-18,'atto','a'],[-15,'femto','f'],[-12,'pico','p'],[-9,'nano','n'],[-6,'micro','µ'],[-3,'milli','m'],[-2,'centi','c'],[-1,'deci','d'],[0,'no prefix',''],[1,'deka','da'],[2,'hecto','h'],[3,'kilo','k'],[6,'mega','M'],[9,'giga','G'],[12,'tera','T'],[15,'peta','P'],[18,'exa','E'],[21,'zetta','Z'],[24,'yotta','Y'],[27,'ronna','R'],[30,'quetta','Q']];
const examples=[[-9,'m','A nanometer is comparable to the size of a small molecule.'],[-6,'m','A micrometer is comparable to the size of a bacterium.'],[-3,'m','A millimeter is comparable to the thickness of a credit card.'],[-2,'m','A centimeter is comparable to the width of a fingernail.'],[0,'m','A meter is comparable to the length of a guitar.'],[3,'m','A kilometer is comparable to a short walk.'],[-9,'s','Light travels about 30 cm in a nanosecond.'],[9,'Hz','A gigahertz is a common scale for processor clock frequencies.']];
function difference(a,b){return a-b;}
if(typeof module!=='undefined')module.exports={prefixes,examples,difference};
if(typeof document!=='undefined'){
 const get=id=>document.getElementById(id), a=get('a'), b=get('b'), unit=get('unit'), example=get('example');
 for(const select of [a,b])for(const [e,n,s] of prefixes){const o=new Option(`${n}${s?' ('+s+')':''}`,e);select.add(o);}
 examples.forEach(([e,u,t],i)=>example.add(new Option(t,i)));
 function power(el,e){el.replaceChildren(document.createTextNode('10'));const sup=document.createElement('sup');sup.textContent=String(e).replace('-','−');el.append(sup);}
 function render(){const x=Number(a.value),y=Number(b.value),u=unit.value,p=prefixes.find(v=>v[0]===x),q=prefixes.find(v=>v[0]===y);get('left').textContent=`1 ${p[2]}${u}`;get('right').textContent=`1 ${q[2]}${u}`;power(get('p1'),x);power(get('p2'),y);get('u1').textContent=u;get('u2').textContent=u;power(get('ratio'),Math.abs(difference(x,y)));get('relation').textContent=x===y?'Both units have the same size.':`The ${x>y?p[2]+u:q[2]+u} is larger by a factor of `;get('ratio').hidden=x===y;get('context').textContent=examples.find(v=>v[0]===x&&v[1]===u)?.[2]||'Each prefix represents a fixed power of ten, regardless of the unit.';}
 function choose(){const [e,u]=examples[Number(example.value)];a.value=e;unit.value=u;render();}
 for(const el of [a,b,unit])el.addEventListener('change',render);get('apply').addEventListener('click',choose);get('reset').addEventListener('click',()=>{a.value=-3;b.value=-6;unit.value='m';example.value=2;render();});get('reset').click();
}
