'use strict';
// Each equality is a ratio of exactly equivalent quantities.
const examples=[
 {label:'Walking distance: 80 m to km',value:80,from:'m',to:'km',a:1000,b:1},
 {label:'Cooking time: 15 min to s',value:15,from:'min',to:'s',a:1,b:60},
 {label:'Desk width: 48 in to cm',value:48,from:'in',to:'cm',a:1,b:2.54},
 {label:'Road distance: 5 mi to m',value:5,from:'mi',to:'m',a:1,b:1609.344},
 {label:'Water volume: 2 L to mL',value:2,from:'L',to:'mL',a:1,b:1000}
];
function convert(e,inverted=false){return {value:e.value*(inverted?e.a/e.b:e.b/e.a),valid:!inverted};}
if(typeof module!=='undefined')module.exports={examples,convert};
if(typeof document!=='undefined'){
 const get=id=>document.getElementById(id), choice=get('example'), invert=get('invert');
 examples.forEach((e,i)=>choice.add(new Option(e.label,i)));
 const fmt=n=>Number(n.toPrecision(12)).toLocaleString('en-US',{maximumSignificantDigits:12,useGrouping:false});
 function unit(id,u,cancel){const el=get(id);el.textContent=u;el.classList.toggle('cancel',cancel);}
 function render(){const e=examples[Number(choice.value)],bad=invert.checked,r=convert(e,bad);
 get('given').textContent=fmt(e.value);get('equality').textContent=`${fmt(e.a)} ${e.from} = ${fmt(e.b)} ${e.to}`;
 get('num').textContent=fmt(bad?e.a:e.b);get('den').textContent=fmt(bad?e.b:e.a);
 unit('given-unit',e.from,!bad);unit('num-unit',bad?e.from:e.to,false);unit('den-unit',bad?e.to:e.from,!bad);
 get('result').textContent=fmt(r.value)+' '+(bad?e.from+'²/'+e.to:e.to);
 const expected=e.b>e.a?'The target unit is smaller, so more pieces are needed and the numerical value increases.':e.b<e.a?'The target unit is larger, so fewer pieces are needed and the numerical value decreases.':'The units have equal size, so the numerical value is unchanged.';
 get('feedback').textContent=bad?`The factor still equals one, but ${e.from} does not cancel. Reverse the fraction so ${e.from} is in the denominator.`:`The ${e.from} units cancel, leaving ${e.to}. ${expected} The physical quantity is unchanged.`;
 }
 choice.addEventListener('change',render);invert.addEventListener('change',render);get('reset').addEventListener('click',()=>{choice.value='0';invert.checked=false;render();});render();
}
