'use strict';
// Exponents are ordered L, M, T. Numerical coefficients are dimensionless.
const dims={d:[1,0,0],v:[1,0,-1],t:[0,0,1],m:[0,1,0],V:[3,0,0],rho:[-3,1,0],A:[2,0,0],w:[1,0,0],h:[1,0,0]};
const product=terms=>terms.reduce((sum,[key,power])=>sum.map((n,i)=>n+dims[key][i]*power),[0,0,0]);
const cases=[
 {label:'Walking distance at constant speed',target:'d',choices:[['vt',[[['v',1],['t',1]]],true],['v + t',[[['v',1]],[['t',1]]],false],['2vt',[[['v',1],['t',1]]],false]]},
 {label:'Mass of a uniform block',target:'m',choices:[['ρV',[[['rho',1],['V',1]]],true],['ρ/V',[[['rho',1],['V',-1]]],false],['3ρV',[[['rho',1],['V',1]]],false]]},
 {label:'Area of a rectangular desk',target:'A',choices:[['wh',[[['w',1],['h',1]]],true],['w + h',[[['w',1]],[['h',1]]],false],['2wh',[[['w',1],['h',1]]],false]]}
];
const equal=(a,b)=>a.every((n,i)=>n===b[i]);
function check(c,j){const [expression,terms,correct]=c.choices[j];const values=terms.map(product);return {expression,values,consistent:values.every(v=>equal(v,dims[c.target])),correct};}
if(typeof module!=='undefined')module.exports={dims,cases,product,check};
if(typeof document!=='undefined'){
 const get=id=>document.getElementById(id), example=get('example'), formula=get('formula');
 const names={d:'distance',v:'speed',t:'time',m:'mass',V:'volume',rho:'density',A:'area',w:'width',h:'length'};
 function notation(el,vector){el.replaceChildren();vector.forEach((n,i)=>{if(!n)return;el.append('LMT'[i]);if(n!==1){const sup=document.createElement('sup');sup.textContent=String(n).replace('-','−');el.append(sup);}});if(vector.every(n=>!n))el.append('1');}
 cases.forEach((c,i)=>example.add(new Option(c.label,i)));
 function render(){const c=cases[+example.value],r=check(c,+formula.value);get('equation').textContent=c.target+' = '+r.expression;notation(get('lhs'),dims[c.target]);const rhs=get('rhs');rhs.replaceChildren();r.values.forEach((v,i)=>{if(i)rhs.append(' + ');const span=document.createElement('span');notation(span,v);rhs.append(span);});get('feedback').textContent=!r.consistent?'Not dimensionally consistent. Each term must match the left side.':r.correct?'Dimensionally consistent, and correct for this physical situation.':'Dimensionally consistent, but incorrect for this situation. Dimensions cannot determine numerical factors.';get('definitions').textContent=[...new Set([c.target,...c.choices.flatMap(x=>x[1].flatMap(t=>t.map(p=>p[0])))])].map(k=>(k==='rho'?'ρ':k)+' = '+names[k]).join('; ');}
 function populate(){formula.replaceChildren();cases[+example.value].choices.forEach((x,i)=>formula.add(new Option(x[0],i)));render();}
 example.addEventListener('change',populate);formula.addEventListener('change',render);get('reset').addEventListener('click',()=>{example.value='0';populate();});populate();
}
