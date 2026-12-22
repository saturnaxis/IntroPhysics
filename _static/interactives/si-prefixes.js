'use strict';
const prefixes=[[-30,'quecto','q'],[-27,'ronto','r'],[-24,'yocto','y'],[-21,'zepto','z'],[-18,'atto','a'],[-15,'femto','f'],[-12,'pico','p'],[-9,'nano','n'],[-6,'micro','µ'],[-3,'milli','m'],[-2,'centi','c'],[-1,'deci','d'],[0,'no prefix',''],[1,'deka','da'],[2,'hecto','h'],[3,'kilo','k'],[6,'mega','M'],[9,'giga','G'],[12,'tera','T'],[15,'peta','P'],[18,'exa','E'],[21,'zetta','Z'],[24,'yotta','Y'],[27,'ronna','R'],[30,'quetta','Q']];
// Exponent, unit, physical context, short menu label, comparison exponent.
const examples=[
 [-9,'m','A nanometer is comparable to the size of a small molecule.','Small molecule (nm)',-6],
 [-6,'m','A micrometer is comparable to the size of a bacterium.','Bacterium (µm)',-3],
 [-3,'m','A millimeter is comparable to the thickness of a credit card.','Credit card (mm)',-6],
 [-2,'m','A centimeter is comparable to the width of a fingernail.','Fingernail (cm)',-3],
 [0,'m','A meter is comparable to the length of a guitar.','Guitar (m)',-2],
 [3,'m','A kilometer is comparable to a short walk.','Short walk (km)',0],
 [-9,'s','Light travels about 30 cm in a nanosecond.','Light travel (ns)',-6],
 [9,'Hz','A gigahertz is a common scale for processor clock frequencies.','Processor (GHz)',6]
];
function difference(a,b){return a-b;}
if(typeof module!=='undefined')module.exports={prefixes,examples,difference};
if(typeof document!=='undefined'){
 const get=id=>document.getElementById(id), a=get('a'), b=get('b'), unit=get('unit'), example=get('example');
 for(const select of [a,b])for(const [e,n,s] of prefixes){const o=new Option(`${n}${s?' ('+s+')':''}`,e);select.add(o);}
 examples.forEach(([e,u,t,label],i)=>example.add(new Option(label,i)));
 function power(el,e){el.replaceChildren(document.createTextNode('10'));const sup=document.createElement('sup');sup.textContent=String(e).replace('-','−');el.append(sup);}
 function render(){const x=Number(a.value),y=Number(b.value),u=unit.value,p=prefixes.find(v=>v[0]===x),q=prefixes.find(v=>v[0]===y);get('left').textContent=`1 ${p[2]}${u}`;get('right').textContent=`1 ${q[2]}${u}`;power(get('p1'),x);power(get('p2'),y);get('u1').textContent=u;get('u2').textContent=u;power(get('ratio'),Math.abs(difference(x,y)));get('relation').textContent=x===y?'Both units have the same size.':`The ${x>y?p[2]+u:q[2]+u} is larger by a factor of `;get('ratio').hidden=x===y;const contexts=[...new Set([x,y].map(e=>examples.find(v=>v[0]===e&&v[1]===u)?.[2]).filter(Boolean))];get('context').textContent=contexts.join(' ')||'Each prefix represents a fixed power of ten, regardless of the unit.';}
 function choose(){if(example.value==='custom')return;const [e,u,,,other]=examples[Number(example.value)];a.value=e;b.value=other;unit.value=u;render();}
 function manual(){const i=examples.findIndex(([e,u,,,other])=>e===Number(a.value)&&u===unit.value&&other===Number(b.value));example.value=i<0?'custom':String(i);render();}
 for(const el of [a,b,unit])el.addEventListener('change',manual);example.addEventListener('change',choose);get('reset').addEventListener('click',()=>{example.value='2';choose();});get('reset').click();
}
